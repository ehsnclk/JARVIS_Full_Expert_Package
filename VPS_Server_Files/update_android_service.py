import os

filepath = '/home/ubuntu/JarvisAgent/app/src/main/java/com/jarvis/agent/SocketManager.kt'
with open(filepath, 'r') as f: content = f.read()

old_socket = '''    fun sendStatus(status: String, message: String) {'''
new_socket = '''    fun sendStatus(status: String, message: String) {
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
    }'''

content = content.replace(old_socket, new_socket)

old_when = '''                        "HOME" -> service.performGlobalHome()'''
new_when = '''                        "HOME" -> service.performGlobalHome()
                        "PLAY_TTS" -> handleTTS(json)'''

content = content.replace(old_when, new_when)
with open(filepath, 'w') as f: f.write(content)

filepath = '/home/ubuntu/JarvisAgent/app/src/main/java/com/jarvis/agent/JarvisAccessibilityService.kt'
with open(filepath, 'r') as f: content = f.read()

old_vars = '''    private lateinit var socketManager: SocketManager'''
new_vars = '''    private lateinit var socketManager: SocketManager
    private var voiceOrbManager: VoiceOrbManager? = null'''
content = content.replace(old_vars, new_vars)

old_conn = '''        socketManager.connect()'''
new_conn = '''        socketManager.connect()
        try {
            voiceOrbManager = VoiceOrbManager(this, socketManager)
            voiceOrbManager?.showOrb()
        } catch (e: Exception) {
            Log.e("JarvisOS", "Failed to show Voice Orb: " + e.message)
        }'''
content = content.replace(old_conn, new_conn)

old_end = '''    }
}'''
new_end = '''    }
    
    fun playTTS(base64Audio: String) {
        voiceOrbManager?.playTTS(base64Audio)
    }
}'''
content = content.replace(old_end, new_end)
with open(filepath, 'w') as f: f.write(content)
