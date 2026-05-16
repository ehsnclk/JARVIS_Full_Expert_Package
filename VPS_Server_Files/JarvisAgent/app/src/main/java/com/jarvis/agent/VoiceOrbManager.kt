package com.jarvis.agent

import android.annotation.SuppressLint
import android.content.Context
import android.graphics.Color
import android.graphics.PixelFormat
import android.graphics.drawable.GradientDrawable
import android.media.AudioFormat
import android.media.AudioRecord
import android.media.MediaPlayer
import android.media.MediaRecorder
import android.os.Handler
import android.os.Looper
import android.util.Base64
import android.util.Log
import android.view.Gravity
import android.view.MotionEvent
import android.view.WindowManager
import android.widget.FrameLayout
import android.widget.TextView
import org.json.JSONObject
import java.io.File
import java.io.FileOutputStream
import kotlin.concurrent.thread

class VoiceOrbManager(private val context: Context, private val socketManager: SocketManager) {
    private var windowManager: WindowManager? = null
    private var orbContainer: FrameLayout? = null
    private var orbText: TextView? = null
    private var isRecording = false
    private var audioRecord: AudioRecord? = null
    private val mainHandler = Handler(Looper.getMainLooper())

    private val idleBg = GradientDrawable().apply {
        shape = GradientDrawable.OVAL
        setColor(Color.parseColor("#DD1A1A2E"))
        setStroke(4, Color.parseColor("#00F2FF"))
    }
    private val activeBg = GradientDrawable().apply {
        shape = GradientDrawable.OVAL
        setColor(Color.parseColor("#DD006600"))
        setStroke(4, Color.parseColor("#00FF00"))
    }

    @SuppressLint("ClickableViewAccessibility")
    fun showOrb() {
        mainHandler.post {
            try {
                if (orbContainer != null) return@post
                windowManager = context.getSystemService(Context.WINDOW_SERVICE) as WindowManager

                orbText = TextView(context).apply {
                    text = "J"
                    textSize = 32f
                    setTextColor(Color.parseColor("#00F2FF"))
                    gravity = Gravity.CENTER
                    background = idleBg
                }

                orbContainer = FrameLayout(context).apply {
                    addView(orbText, FrameLayout.LayoutParams(160, 160))
                }

                orbContainer?.setOnTouchListener { _, event ->
                    Log.d("JarvisOS", "Touch event: " + event.action)
                    when (event.action) {
                        MotionEvent.ACTION_DOWN -> {
                            orbText?.background = activeBg
                            orbText?.setTextColor(Color.WHITE)
                            startRecording()
                            true
                        }
                        MotionEvent.ACTION_UP, MotionEvent.ACTION_CANCEL -> {
                            orbText?.background = idleBg
                            orbText?.setTextColor(Color.parseColor("#00F2FF"))
                            stopRecording()
                            true
                        }
                        else -> true
                    }
                }

                val params = WindowManager.LayoutParams(
                    180, 180,
                    WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,
                    WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE or
                        WindowManager.LayoutParams.FLAG_LAYOUT_IN_SCREEN or
                        WindowManager.LayoutParams.FLAG_WATCH_OUTSIDE_TOUCH,
                    PixelFormat.TRANSLUCENT
                )
                params.gravity = Gravity.TOP or Gravity.END
                params.x = 20
                params.y = 400

                windowManager?.addView(orbContainer, params)
                Log.d("JarvisOS", "Voice Orb displayed successfully!")
            } catch (e: Exception) {
                Log.e("JarvisOS", "Failed to show Voice Orb: " + e.message)
                e.printStackTrace()
            }
        }
    }

    @SuppressLint("MissingPermission")
    private fun startRecording() {
        if (isRecording) return
        Log.d("JarvisOS", "Starting voice recording after 500ms delay...")
        // Delay 500ms to skip touch/click noise
        mainHandler.postDelayed({ actuallyStartRecording() }, 500)
    }

    @SuppressLint("MissingPermission")
    private fun actuallyStartRecording() {
        if (isRecording) return
        Log.d("JarvisOS", "Recording NOW...")
        val sampleRate = 16000
        val channelConfig = AudioFormat.CHANNEL_IN_MONO
        val audioFormat = AudioFormat.ENCODING_PCM_16BIT
        val minBufferSize = AudioRecord.getMinBufferSize(sampleRate, channelConfig, audioFormat)

        try {
            audioRecord = AudioRecord(MediaRecorder.AudioSource.MIC, sampleRate, channelConfig, audioFormat, minBufferSize * 4)
            audioRecord?.startRecording()
            isRecording = true
            Log.d("JarvisOS", "Voice recording STARTED.")

            thread {
                val audioData = mutableListOf<Byte>()
                val buffer = ByteArray(minBufferSize)
                while (isRecording) {
                    val readSize = audioRecord?.read(buffer, 0, buffer.size) ?: 0
                    if (readSize > 0) {
                        for (i in 0 until readSize) audioData.add(buffer[i])
                    }
                }
                audioRecord?.stop()
                audioRecord?.release()
                audioRecord = null
                Log.d("JarvisOS", "Voice recording STOPPED. Bytes: " + audioData.size)

                if (audioData.size > 1000) {
                    val base64Audio = Base64.encodeToString(audioData.toByteArray(), Base64.NO_WRAP)
                    val json = JSONObject()
                    json.put("voice_audio", base64Audio)
                    socketManager.sendTree(json.toString())
                    Log.d("JarvisOS", "Voice audio sent to server. Size: " + base64Audio.length)
                } else {
                    Log.w("JarvisOS", "Audio too short, not sending.")
                }
            }
        } catch (e: Exception) {
            Log.e("JarvisOS", "Recording error: " + e.message)
            e.printStackTrace()
        }
    }

    private fun stopRecording() {
        Log.d("JarvisOS", "Stopping voice recording...")
        isRecording = false
    }

    fun playTTS(base64Audio: String) {
        thread {
            try {
                val audioBytes = Base64.decode(base64Audio, Base64.DEFAULT)
                val tempFile = File(context.cacheDir, "tts_response.mp3")
                FileOutputStream(tempFile).use { it.write(audioBytes) }

                mainHandler.post {
                    try {
                        val mediaPlayer = MediaPlayer()
                        mediaPlayer.setDataSource(tempFile.absolutePath)
                        mediaPlayer.prepare()
                        mediaPlayer.start()
                        Log.d("JarvisOS", "TTS playback started.")
                        mediaPlayer.setOnCompletionListener {
                            it.release()
                            tempFile.delete()
                        }
                    } catch (e: Exception) {
                        Log.e("JarvisOS", "TTS MediaPlayer error: " + e.message)
                    }
                }
            } catch (e: Exception) {
                Log.e("JarvisOS", "TTS Playback error: " + e.message)
            }
        }
    }
}
