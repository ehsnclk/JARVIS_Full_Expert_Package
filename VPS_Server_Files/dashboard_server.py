import os
import json
import asyncio
import sqlite3
import requests
import uuid
from fastapi import FastAPI, WebSocket, Body
from fastapi.responses import HTMLResponse, FileResponse
import socketio
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
from fastembed import TextEmbedding
import base64
import httpx

sio = socketio.AsyncServer(async_mode='asgi', cors_allowed_origins='*')
app = FastAPI()
app_asgi = socketio.ASGIApp(sio, app)

OPENROUTER_API_KEY = 'sk-or-v1-REDACTED'
LLM_MODEL = 'google/gemini-2.5-flash'
AUTH_SECRET = 'JARVIS_ELITE_COUNCIL_2026'
DEEPGRAM_API_KEY = '4cf9eab9c01b3bc1771ea4d59673f272c4746a7b'
ELEVENLABS_API_KEY = 'sk_546934a6c838159a7c8fa8794af936b33b09d732871fb646'
ELEVENLABS_VOICE_ID = 'pNInz6obpgDQGcFmaJgB' # Adam

android_socket = None
latest_ui_tree = {}
APK_PATH = '/home/ubuntu/JarvisAgent/app/build/outputs/apk/debug/app-debug.apk'

# Initialize Qdrant & Embedding Model
print('Initializing FastEmbed Model...')
embedding_model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
print('Connecting to Qdrant...')
qdrant = QdrantClient("localhost", port=6333)

COLLECTION_NAME = "jarvis_memory"
if not qdrant.collection_exists(COLLECTION_NAME):
    qdrant.create_collection(
        collection_name=COLLECTION_NAME,
        vectors_config=VectorParams(size=384, distance=Distance.COSINE),
    )

def minify_tree(node):
    if not isinstance(node, dict): return None
    children = node.get('children', [])
    new_children = []
    for c in children:
        mc = minify_tree(c)
        if mc: new_children.append(mc)
    has_text = bool(node.get('text'))
    has_desc = bool(node.get('contentDescription'))
    is_clickable = node.get('clickable', False)
    is_scrollable = node.get('scrollable', False)
    keep = has_text or has_desc or is_clickable or is_scrollable or bool(new_children)
    if not keep: return None
    clean_node = {}
    if node.get('class'): clean_node['class'] = node['class'].split('.')[-1]
    if node.get('id'): clean_node['id'] = node['id'].split('/')[-1]
    if has_text: clean_node['text'] = node['text']
    if has_desc: clean_node['contentDescription'] = node['contentDescription']
    if is_clickable: clean_node['clickable'] = True
    if is_scrollable: clean_node['scrollable'] = True
    if new_children: clean_node['children'] = new_children
    return clean_node

@app.get('/download-apk')
async def download_apk():
    return FileResponse(APK_PATH, filename='jarvis-v1.16.apk')

HTML_CONTENT = """
<!DOCTYPE html>
<html>
<head>
    <title>JARVIS Live Monitor</title>
    <script src="https://cdn.socket.io/4.7.2/socket.io.min.js"></script>
    <script src="https://cdn.tailwindcss.com"></script>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700&display=swap');
        body { background-color: #050a10; color: #00f2ff; font-family: 'Orbitron', sans-serif; }
        .stark-border { border: 1px solid #00f2ff; box-shadow: 0 0 15px rgba(0, 242, 255, 0.3); }
        .glow-text { text-shadow: 0 0 10px #00f2ff; }
        .log-box { font-family: monospace; font-size: 0.8rem; }
    </style>
</head>
<body class="p-8">
    <div class="max-w-[1400px] mx-auto">
        <header class="flex justify-between items-center mb-4">
            <h1 class="text-4xl font-bold glow-text">JARVIS OMEGA LIVE</h1>
            <div class="flex items-center space-x-6">
                <div class="text-purple-400">🧠 VECTORS: <span id="vector-count">0</span></div>
                <div class="flex items-center space-x-2">
                    <span id="status-dot" class="w-3 h-3 bg-red-500 rounded-full animate-pulse"></span>
                    <span id="status-text">DISCONNECTED</span>
                </div>
            </div>
        </header>
        <div id="read-only-banner" class="hidden w-full bg-red-900 border-2 border-red-500 text-red-100 p-4 rounded-lg mb-8 text-center font-bold text-xl animate-pulse">
            ⚠️ JARVIS ENTERED READ-ONLY MODE (SENSITIVE APP DETECTED) ⚠️
        </div>

        <div class="grid grid-cols-12 gap-6">
            <div class="col-span-4 stark-border bg-black/40 p-6 rounded-lg h-[600px] overflow-y-auto">
                <h2 class="text-xl mb-4 border-b border-cyan-900 pb-2">UI MAPPING (MINIFIED)</h2>
                <pre id="ui-tree" class="log-box text-cyan-400"></pre>
            </div>
            <div class="col-span-4 stark-border bg-black/40 p-6 rounded-lg h-[600px] flex flex-col">
                <h2 class="text-xl mb-4 border-b border-cyan-900 pb-2">AGENT LOGS</h2>
                <div id="logs" class="log-box flex-grow overflow-y-auto space-y-2 mb-4"></div>
                <div class="border-t border-cyan-900 pt-4">
                    <input type="text" id="cmd-input" placeholder="JARVIS COMMAND..." 
                           class="w-full bg-black border border-cyan-500 p-2 text-cyan-300 outline-none focus:glow-text">
                </div>
            </div>
            <div class="col-span-4 stark-border bg-black/40 p-6 rounded-lg h-[600px] flex flex-col">
                <h2 class="text-xl mb-4 border-b border-purple-900 pb-2 text-purple-400">SEMANTIC MEMORY (QDRANT)</h2>
                <div id="shadow-logs" class="log-box flex-grow overflow-y-auto space-y-2 text-purple-300"></div>
            </div>
        </div>
    </div>

    <script>
        const socket = io();
        const treeEl = document.getElementById('ui-tree');
        const logsEl = document.getElementById('logs');
        const shadowLogsEl = document.getElementById('shadow-logs');
        const statusDot = document.getElementById('status-dot');
        const statusText = document.getElementById('status-text');
        const cmdInput = document.getElementById('cmd-input');
        const vectorCount = document.getElementById('vector-count');

        socket.on('connect', () => {
            statusDot.classList.replace('bg-red-500', 'bg-green-500');
            statusText.innerText = 'CONNECTED';
        });

        socket.on('read_only_mode', (active) => {
            const banner = document.getElementById('read-only-banner');
            if (active) banner.classList.remove('hidden');
        });

        socket.on('android_data', (data) => {
            treeEl.innerText = JSON.stringify(data, null, 2);
            if (data && data.is_sensitive) {
                document.getElementById('read-only-banner').classList.remove('hidden');
            } else {
                document.getElementById('read-only-banner').classList.add('hidden');
            }
        });
        
        socket.on('agent_log', (msg) => {
            const div = document.createElement('div');
            div.className = 'border-l-2 border-cyan-900 pl-2 py-1';
            div.innerText = '[' + new Date().toLocaleTimeString() + '] ' + msg;
            logsEl.prepend(div);
        });

        socket.on('shadow_log', (msg) => {
            const div = document.createElement('div');
            div.className = 'border-l-2 border-purple-900 pl-2 py-1';
            div.innerText = '[' + new Date().toLocaleTimeString() + '] ' + msg;
            shadowLogsEl.prepend(div);
        });
        
        socket.on('vector_count', (count) => {
            vectorCount.innerText = count;
        });

        cmdInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const cmd = cmdInput.value;
                const div = document.createElement('div');
                div.className = 'border-l-2 border-cyan-900 pl-2 py-1';
                div.innerText = '[' + new Date().toLocaleTimeString() + '] USER: ' + cmd;
                logsEl.prepend(div);
                socket.emit('ui_command', cmd);
                cmdInput.value = '';
            }
        });
    </script>
</body>
</html>
"""

@app.get('/')
async def get():
    return HTMLResponse(HTML_CONTENT)

@app.websocket('/v1/chat/completions')
async def websocket_endpoint(websocket: WebSocket):
    # Note: FastAPI WebSocket default max size is 16MB, should be enough
    global android_socket, latest_ui_tree
    auth = websocket.query_params.get('auth')
    if auth != AUTH_SECRET:
        await websocket.close(code=1008)
        return
        
    await websocket.accept()
    android_socket = websocket
    
    # Broadcast initial vector count
    try:
        count = qdrant.count(collection_name=COLLECTION_NAME).count
        await sio.emit('vector_count', count)
    except: pass

    try:
        while True:
            try:
                data = await websocket.receive_text()
            except Exception as recv_err:
                print(f"WebSocket receive error: {recv_err}")
                break
            try:
                payload = json.loads(data)
                if "status_update" in payload:
                    await sio.emit('agent_log', f"[SYSTEM] {payload.get('message')}")
                    if payload.get('status_update') == 'READ_ONLY':
                        await sio.emit('read_only_mode', True)
                elif "voice_audio" in payload:
                    audio_data = payload['voice_audio']
                    asyncio.create_task(handle_voice_command(audio_data))
                elif "shadow_event" in payload:
                    event_type = payload.get("shadow_event")
                    pkg = payload.get("package", "unknown")
                    desc = payload.get("desc", "")
                    text = payload.get("text", "")
                    
                    semantic_str = f"User executed {event_type} on UI element '{desc}' "
                    if text: semantic_str += f"and typed '{text}' "
                    semantic_str += f"inside the app {pkg}."
                    
                    # Convert to vector
                    embeddings = list(embedding_model.embed([semantic_str]))
                    vector = embeddings[0].tolist()
                    
                    # Save to Qdrant
                    qdrant.upsert(
                        collection_name=COLLECTION_NAME,
                        points=[
                            PointStruct(
                                id=str(uuid.uuid4()),
                                vector=vector,
                                payload={"semantic_memory": semantic_str, "package": pkg}
                            )
                        ]
                    )
                    
                    # Update count and logs
                    count = qdrant.count(collection_name=COLLECTION_NAME).count
                    await sio.emit('vector_count', count)
                    await sio.emit('shadow_log', f"Saved to Qdrant: {semantic_str}")
                    
                else:
                    minified = minify_tree(payload)
                    if minified:
                        latest_ui_tree = minified
                        await sio.emit('android_data', minified)
            except Exception as e:
                pass
    except Exception as e:
        print(f"WebSocket disconnected: {e}")
        android_socket = None

async def search_memory(query):
    try:
        query_vector = list(embedding_model.embed([query]))[0].tolist()
        search_result = qdrant.query_points(
            collection_name=COLLECTION_NAME,
            query=query_vector,
            limit=3
        )
        memories = [hit.payload['semantic_memory'] for hit in search_result.points]
        return memories
    except Exception as e:
        print(f"Memory search error: {e}")
        return []

async def ask_llm(goal, ui_tree, past_memories):
    memory_str = chr(10).join(past_memories) if past_memories else "No past memories."
    ui_str = ui_tree if isinstance(ui_tree, str) else json.dumps(ui_tree)
    if len(ui_str) > 8000:
        ui_str = ui_str[:8000]
    prompt = "You are JARVIS, an autonomous Android AI agent. Your goal is: " + goal + "\n\n"
    prompt += "RULE 1: If the goal is a KNOWLEDGE QUESTION about weather, math, trivia, time or currency, you MUST respond with action SPEAK and put your answer in text field. Do NOT open any app or browser. Just answer directly.\n"
    prompt += "RULE 2: If the goal requires using the phone like opening an app, sending a message, or playing music, use CLICK, TYPE, SCROLL_DOWN, SCROLL_UP, BACK, or HOME.\n"
    prompt += "RULE 3: To open an app, go HOME first, then CLICK the app icon. NEVER open Jarvis OS Agent app.\n"
    prompt += "RULE 4: For CLICK, target_desc must EXACTLY match the UI tree text case-sensitively.\n"
    prompt += "RULE 5: In search results, CLICK the most relevant result.\n"
    prompt += "RULE 6: When goal is achieved, set status to DONE.\n\n"
    prompt += "User past behavior:\n" + memory_str + "\n\n"
    prompt += "Current screen UI tree:\n" + ui_str + "\n\n"
    prompt += 'Return ONLY valid JSON with fields: status, action, target_desc, text, reasoning'
    headers = {"Authorization": "Bearer " + OPENROUTER_API_KEY, "Content-Type": "application/json"}
    data = {"model": LLM_MODEL, "messages": [{"role": "user", "content": prompt}], "response_format": {"type": "json_object"}}
    loop = asyncio.get_event_loop()
    response = await loop.run_in_executor(None, lambda: requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data).json())
    return json.loads(response["choices"][0]["message"]["content"])


async def generate_tts(text):
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{ELEVENLABS_VOICE_ID}?output_format=mp3_44100_128"
    headers = {
        "xi-api-key": ELEVENLABS_API_KEY,
        "Content-Type": "application/json"
    }
    data = {
        "text": text,
        "model_id": "eleven_multilingual_v2",
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}
    }
    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=data, headers=headers, timeout=10.0)
        if response.status_code == 200:
            return base64.b64encode(response.content).decode('utf-8')
    return None

async def process_audio_stt(base64_audio):
    import struct
    try:
        url = "https://api.deepgram.com/v1/listen?model=nova-2&language=tr&smart_format=true"
        headers = {
            "Authorization": f"Token {DEEPGRAM_API_KEY}",
            "Content-Type": "audio/wav"
        }
        pcm_bytes = base64.b64decode(base64_audio)
        print(f"PCM audio size: {len(pcm_bytes)} bytes")
        # Wrap raw PCM in WAV header
        sample_rate = 16000
        num_channels = 1
        bits_per_sample = 16
        data_size = len(pcm_bytes)
        wav_header = struct.pack('<4sI4s4sIHHIIHH4sI',
            b'RIFF', 36 + data_size, b'WAVE',
            b'fmt ', 16, 1, num_channels, sample_rate,
            sample_rate * num_channels * bits_per_sample // 8,
            num_channels * bits_per_sample // 8, bits_per_sample,
            b'data', data_size)
        wav_bytes = wav_header + pcm_bytes
        async with httpx.AsyncClient() as client:
            response = await client.post(url, content=wav_bytes, headers=headers, timeout=15.0)
            print(f"Deepgram status: {response.status_code}")
            if response.status_code == 200:
                res_json = response.json()
                transcript = res_json['results']['channels'][0]['alternatives'][0]['transcript']
                print(f"Transcript: {transcript}")
                return transcript
            else:
                print(f"Deepgram error body: {response.text[:200]}")
    except Exception as e:
        print(f"STT Exception: {e}")
    return ""

async def handle_voice_command(audio_data):
    try:
        await sio.emit('agent_log', "[SYSTEM] Processing voice...")
        transcript = await process_audio_stt(audio_data)
        if transcript:
            await sio.emit('agent_log', f"[SYSTEM] Heard: {transcript}")
            await agent_loop('broadcast', transcript)
        else:
            await sio.emit('agent_log', "[SYSTEM] Could not understand. Try speaking louder and longer.")
    except Exception as e:
        print(f"Voice handler error: {e}")
        await sio.emit('agent_log', f"[SYSTEM] Voice Error: {e}")

async def agent_loop(sid, goal):
    global android_socket, latest_ui_tree
    try:
        await sio.emit('agent_log', f'Searching Qdrant memory for: {goal}...', room=sid)
        
        past_memories = await search_memory(goal)
        if past_memories:
            for m in past_memories:
                await sio.emit('agent_log', f'🧠 Found Memory: {m}', room=sid)
        else:
            await sio.emit('agent_log', 'No relevant past memories found.', room=sid)
            
        await sio.emit('agent_log', f'Starting Agentic Loop for goal: {goal}', room=sid)
        start_tts = await generate_tts("Hemen hallediyorum patron.")
        if start_tts and android_socket:
            await android_socket.send_text(json.dumps({"action": "PLAY_TTS", "audio": start_tts}))
        
        if not android_socket:
            await sio.emit('agent_log', 'Error: Phone disconnected.', room=sid)
            return

        max_steps = 15
        for step in range(max_steps):
            await sio.emit('agent_log', f'--- Step {step + 1}/15 ---', room=sid)
            try:
                ui_tree_str = json.dumps(latest_ui_tree) if isinstance(latest_ui_tree, dict) else str(latest_ui_tree)
                if len(ui_tree_str) > 8000:
                    ui_tree_str = ui_tree_str[:8000]
                plan = await ask_llm(goal, ui_tree_str, past_memories)
                status = plan.get('status', 'IN_PROGRESS')
                reasoning = plan.get('reasoning', 'No reasoning provided')
                
                await sio.emit('agent_log', f'Thinking: {reasoning}', room=sid)
                
                action_type = plan.get('action')
                
                if status == 'DONE' or action_type == 'SPEAK':
                    speak_text = plan.get('text', 'İşlem tamamlandı patron.')
                    await sio.emit('agent_log', f'🗣️ Jarvis: {speak_text}', room=sid)
                    tts_audio = await generate_tts(speak_text)
                    if tts_audio and android_socket:
                        await android_socket.send_text(json.dumps({"action": "PLAY_TTS", "audio": tts_audio}))
                    break
                
                action_msg = {"action": action_type}
                if action_type in ['CLICK', 'TYPE']:
                    action_msg['target_desc'] = plan.get('target_desc')
                if action_type == 'TYPE':
                    action_msg['text'] = plan.get('text')
                    
                await android_socket.send_text(json.dumps(action_msg))
                target_str = action_msg.get('target_desc', '')
                await sio.emit('agent_log', f'Executed {action_type} on {target_str}', room=sid)
                await asyncio.sleep(2.5)
                
            except Exception as e:
                print(f'Step error: {e}')
                await sio.emit('agent_log', f'Step Error: {e}', room=sid)
                break
                
        else:
            await sio.emit('agent_log', '❌ Max steps reached.', room=sid)
    except Exception as loop_err:
        print(f'Agent loop error: {loop_err}')
        await sio.emit('agent_log', f'Agent Error: {loop_err}', room=sid)

@sio.on('ui_command')
async def handle_command(sid, cmd):
    asyncio.create_task(agent_loop(sid, cmd))

if __name__ == '__main__':
    import uvicorn
    uvicorn.run(app_asgi, host='0.0.0.0', port=8080, ws_max_size=33554432)
