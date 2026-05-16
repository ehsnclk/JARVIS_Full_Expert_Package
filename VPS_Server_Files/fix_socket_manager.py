import os
filepath = '/home/ubuntu/JarvisAgent/app/src/main/java/com/jarvis/agent/SocketManager.kt'
with open(filepath, 'r') as f: content = f.read()

# Fix the broken TTS handler section
start_idx = content.find('fun sendStatus')
if start_idx != -1:
    content = content[:start_idx] + '''fun sendStatus(status: String, message: String) {
        val json = JSONObject()
        json.put("status_update", status)
        json.put("message", message)
        webSocket?.send(json.toString())
    }

    fun handleTTS(json: JSONObject) {
        val base64Audio = json.optString("audio")
        if (base64Audio.isNotEmpty()) {
            service.playTTS(base64Audio)
        }
    }
}
'''
    with open(filepath, 'w') as f: f.write(content)
