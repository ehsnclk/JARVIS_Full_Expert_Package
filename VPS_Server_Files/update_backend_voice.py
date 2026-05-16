import os
filepath = '/home/ubuntu/dashboard_server.py'
with open(filepath, 'r') as f: content = f.read()

content = content.replace('from fastembed import TextEmbedding', 'from fastembed import TextEmbedding\nimport base64\nimport httpx')

auth_section = "AUTH_SECRET = 'JARVIS_ELITE_COUNCIL_2026'"
new_auth_section = """AUTH_SECRET = 'JARVIS_ELITE_COUNCIL_2026'
DEEPGRAM_API_KEY = '4cf9eab9c01b3bc1771ea4d59673f272c4746a7b'
ELEVENLABS_API_KEY = 'sk_546934a6c838159a7c8fa8794af936b33b09d732871fb646'
ELEVENLABS_VOICE_ID = 'pNInz6obpgDQGcFmaJgB' # Adam"""
content = content.replace(auth_section, new_auth_section)

tts_code = """async def generate_tts(text):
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
    url = "https://api.deepgram.com/v1/listen?model=nova-2&language=tr&smart_format=true"
    headers = {
        "Authorization": f"Token {DEEPGRAM_API_KEY}",
        "Content-Type": "audio/x-raw;layout=interleaved;rate=16000;format=s16le;channels=1"
    }
    audio_bytes = base64.b64decode(base64_audio)
    async with httpx.AsyncClient() as client:
        response = await client.post(url, content=audio_bytes, headers=headers, timeout=10.0)
        if response.status_code == 200:
            res_json = response.json()
            transcript = res_json['results']['channels'][0]['alternatives'][0]['transcript']
            return transcript
    return ""

async def agent_loop(sid, goal):"""
content = content.replace("async def agent_loop(sid, goal):", tts_code)

loop_start = "    await sio.emit('agent_log', f'Starting Agentic Loop for goal: {goal}', room=sid)"
new_loop_start = """    await sio.emit('agent_log', f'Starting Agentic Loop for goal: {goal}', room=sid)
    start_tts = await generate_tts("Hemen hallediyorum patron.")
    if start_tts and android_socket:
        await android_socket.send_text(json.dumps({"action": "PLAY_TTS", "audio": start_tts}))"""
content = content.replace(loop_start, new_loop_start)

loop_end = """            if status == 'DONE':
                await sio.emit('agent_log', '✅ Goal Achieved!', room=sid)
                break"""
new_loop_end = """            if status == 'DONE':
                await sio.emit('agent_log', '✅ Goal Achieved!', room=sid)
                end_tts = await generate_tts("İşlem tamamlandı patron.")
                if end_tts and android_socket:
                    await android_socket.send_text(json.dumps({"action": "PLAY_TTS", "audio": end_tts}))
                break"""
content = content.replace(loop_end, new_loop_end)

ws_logic = "                elif \"shadow_event\" in payload:"
new_ws_logic = """                elif "voice_audio" in payload:
                    await sio.emit('agent_log', "[SYSTEM] Receiving Voice Command...")
                    transcript = await process_audio_stt(payload['voice_audio'])
                    if transcript:
                        await sio.emit('agent_log', f"[SYSTEM] Heard: {transcript}")
                        asyncio.create_task(agent_loop(sid if sid else 'broadcast', transcript))
                elif "shadow_event" in payload:"""
content = content.replace(ws_logic, new_ws_logic)

with open(filepath, 'w') as f: f.write(content)
print('Dashboard server updated for Voice Phase.')
