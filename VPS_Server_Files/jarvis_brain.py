
import os
import json
import time
import requests
import socketio

# Configuration
OPENROUTER_API_KEY = 'sk-or-v1-REDACTED'
DASHBOARD_URL = 'http://localhost:8080'
LLM_MODEL = 'google/gemini-2.5-pro'

sio = socketio.Client()
latest_ui_tree = {}

def ask_jarvis(command, ui_tree):
    print(f"[BRAIN] Thinking about command: {command}")
    prompt = f"""
    You are JARVIS, an autonomous AI agent controlling an Android phone.
    The user wants to do: '{command}'
    
    Here is the current UI tree in JSON format:
    {json.dumps(ui_tree, indent=2)}
    
    Find the specific UI element that needs to be interacted with to accomplish the user's goal.
    If the action requires clicking a button, return an action of type 'CLICK'.
    If the action requires typing text into a field, return an action of type 'TYPE' and the text.
    
    Return ONLY a valid JSON object in the following format, nothing else:
    {{
        "action": "CLICK" or "TYPE",
        "target_id": "the_exact_id_from_the_json",
        "text": "text to type if action is TYPE, otherwise omit",
        "reasoning": "A short sentence explaining why you chose this element."
    }}
    """
    
    headers = {
        'Authorization': f'Bearer {OPENROUTER_API_KEY}',
        'Content-Type': 'application/json'
    }
    data = {
        'model': LLM_MODEL,
        'messages': [{'role': 'user', 'content': prompt}],
        'response_format': {'type': 'json_object'}
    }
    
    try:
        response = requests.post('https://openrouter.ai/api/v1/chat/completions', headers=headers, json=data)
        result = response.json()
        content = result['choices'][0]['message']['content']
        print(f"[BRAIN] LLM Output: {content}")
        return json.loads(content)
    except Exception as e:
        print(f"[BRAIN] Error calling LLM: {e}")
        return None

@sio.event
def connect():
    print('[BRAIN] Connected to Dashboard')

@sio.on('android_data')
def on_android_data(data):
    global latest_ui_tree
    latest_ui_tree = data

@sio.on('ui_command')
def on_command(data):
    global latest_ui_tree
    print(f"[BRAIN] Received Command: {data}")
    if not latest_ui_tree:
        print("[BRAIN] Error: No UI tree available yet.")
        return
        
    action_plan = ask_jarvis(data, latest_ui_tree)
    if action_plan:
        print(f"[BRAIN] Executing Plan: {action_plan}")
        # Send action to the dashboard server's action endpoint
        try:
            requests.post(f'{DASHBOARD_URL}/v1/action', json=action_plan)
            print("[BRAIN] Action sent to Android!")
        except Exception as e:
            print(f"[BRAIN] Failed to send action: {e}")

if __name__ == '__main__':
    print("[BRAIN] Starting Jarvis Core...")
    sio.connect(DASHBOARD_URL)
    sio.wait()
