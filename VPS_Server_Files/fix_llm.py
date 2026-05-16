import os
filepath = "/home/ubuntu/dashboard_server.py"
with open(filepath, "r") as f: content = f.read()

start = content.find("async def ask_llm(")
end = content.find("\nasync def generate_tts")

new_func = 'async def ask_llm(goal, ui_tree, past_memories):\n'
new_func += '    memory_str = chr(10).join(past_memories) if past_memories else "No past memories."\n'
new_func += '    ui_str = ui_tree if isinstance(ui_tree, str) else json.dumps(ui_tree)\n'
new_func += '    if len(ui_str) > 8000:\n'
new_func += '        ui_str = ui_str[:8000]\n'
new_func += '    prompt = "You are JARVIS, an autonomous Android AI agent. Your goal is: " + goal + "\\n\\n"\n'
new_func += '    prompt += "RULE 1: If the goal is a KNOWLEDGE QUESTION about weather, math, trivia, time or currency, you MUST respond with action SPEAK and put your answer in text field. Do NOT open any app or browser. Just answer directly.\\n"\n'
new_func += '    prompt += "RULE 2: If the goal requires using the phone like opening an app, sending a message, or playing music, use CLICK, TYPE, SCROLL_DOWN, SCROLL_UP, BACK, or HOME.\\n"\n'
new_func += '    prompt += "RULE 3: To open an app, go HOME first, then CLICK the app icon. NEVER open Jarvis OS Agent app.\\n"\n'
new_func += '    prompt += "RULE 4: For CLICK, target_desc must EXACTLY match the UI tree text case-sensitively.\\n"\n'
new_func += '    prompt += "RULE 5: In search results, CLICK the most relevant result.\\n"\n'
new_func += '    prompt += "RULE 6: When goal is achieved, set status to DONE.\\n\\n"\n'
new_func += '    prompt += "User past behavior:\\n" + memory_str + "\\n\\n"\n'
new_func += '    prompt += "Current screen UI tree:\\n" + ui_str + "\\n\\n"\n'
new_func += "    prompt += 'Return ONLY valid JSON with fields: status, action, target_desc, text, reasoning'\n"
new_func += '    headers = {"Authorization": "Bearer " + OPENROUTER_API_KEY, "Content-Type": "application/json"}\n'
new_func += '    data = {"model": LLM_MODEL, "messages": [{"role": "user", "content": prompt}], "response_format": {"type": "json_object"}}\n'
new_func += '    loop = asyncio.get_event_loop()\n'
new_func += '    response = await loop.run_in_executor(None, lambda: requests.post("https://openrouter.ai/api/v1/chat/completions", headers=headers, json=data).json())\n'
new_func += '    return json.loads(response["choices"][0]["message"]["content"])\n'
new_func += '\n'

content = content[:start] + new_func + content[end:]
with open(filepath, "w") as f: f.write(content)
print("Fixed.")
