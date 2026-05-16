package com.jarvis.agent

import android.util.Log
import okhttp3.*
import org.json.JSONObject

class SocketManager(private val service: JarvisAccessibilityService) {
    private var webSocket: WebSocket? = null
    private val client = OkHttpClient()

    fun connect() {
        val wssUrl = "wss://eyed-unwrap-adequate-looks.trycloudflare.com/v1/chat/completions?auth=JARVIS_ELITE_COUNCIL_2026"
        Log.d("JarvisOS", "Connecting directly to: " + wssUrl)

        val request = Request.Builder().url(wssUrl).build()
        webSocket = client.newWebSocket(request, object : WebSocketListener() {
            override fun onOpen(webSocket: WebSocket, response: Response) {
                Log.d("JarvisOS", "WebSocket Connected")
            }
            override fun onMessage(webSocket: WebSocket, text: String) {
                try {
                    val json = JSONObject(text)
                    val action = json.optString("action")
                    val targetDesc = json.optString("target_desc")

                    when (action) {
                        "CLICK" -> service.performClickByDescription(targetDesc)
                        "TYPE" -> {
                            val payload = json.optString("text")
                            service.typeTextByDescription(targetDesc, payload)
                        }
                        "ENTER" -> service.pressEnterGesture()
                        "SCROLL_DOWN" -> service.performScroll(forward = true)
                        "SCROLL_UP" -> service.performScroll(forward = false)
                        "BACK" -> service.performGlobalBack()
                        "HOME" -> service.performGlobalHome()
                        "PLAY_TTS" -> {
                            val audio = json.optString("audio")
                            if (audio.isNotEmpty()) {
                                service.playTTS(audio)
                            }
                        }
                    }
                } catch (e: Exception) {
                    Log.e("JarvisOS", "Action error: " + e.message)
                }
            }
            override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
                Log.e("JarvisOS", "WebSocket Failure: " + t.message)
            }
        })
    }

    fun sendTree(jsonTree: String) {
        webSocket?.send(jsonTree)
    }

    fun sendStatus(status: String, message: String) {
        val json = JSONObject()
        json.put("status_update", status)
        json.put("message", message)
        webSocket?.send(json.toString())
    }
}
