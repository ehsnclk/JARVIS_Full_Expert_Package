package com.jarvis.agent

import android.accessibilityservice.AccessibilityService
import android.accessibilityservice.GestureDescription
import android.graphics.Path
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.Log
import android.view.accessibility.AccessibilityEvent
import android.view.accessibility.AccessibilityNodeInfo
import org.json.JSONObject

class JarvisAccessibilityService : AccessibilityService() {
    private lateinit var socketManager: SocketManager
    private var voiceOrbManager: VoiceOrbManager? = null

    private val sensitiveKeywords = listOf(
        "binance", "garanti", "ziraat", "akbank", "papara", "kuveyt", "deniz",
        "wallet", "bank", "crypto", "1password", "bitmart",
        "btcturk", "paribu", "enpara"
    )

    override fun onServiceConnected() {
        Log.d("JarvisOS", "Service Connected - v1.16")
        socketManager = SocketManager(this)
        socketManager.connect()

        // Delay orb creation slightly to ensure service is fully ready
        Handler(Looper.getMainLooper()).postDelayed({
            try {
                voiceOrbManager = VoiceOrbManager(this, socketManager)
                voiceOrbManager?.showOrb()
                Log.d("JarvisOS", "Voice Orb Manager initialized.")
            } catch (e: Exception) {
                Log.e("JarvisOS", "Voice Orb init failed: " + e.message)
            }
        }, 2000)
    }

    private fun isSensitiveAppActive(): Boolean {
        val pkg = rootInActiveWindow?.packageName?.toString()?.lowercase() ?: return false
        return sensitiveKeywords.any { pkg.contains(it) }
    }

    override fun onAccessibilityEvent(event: AccessibilityEvent) {
        // SHADOW MODE: Catch User Clicks and Text Changes (Do not depend on rootInActiveWindow for events)
        try {
            if (event.eventType == AccessibilityEvent.TYPE_VIEW_CLICKED) {
                val node = event.source
                if (node != null) {
                    var desc = node.contentDescription?.toString() ?: node.text?.toString() ?: ""
                    if (desc.isEmpty()) {
                        val resId = node.viewIdResourceName?.toString()
                        desc = if (resId != null) resId.substringAfterLast("/") else node.className?.toString()?.substringAfterLast(".") ?: "Unknown Element"
                    }
                    val pkg = event.packageName?.toString() ?: ""

                    val shadowJson = JSONObject()
                    shadowJson.put("shadow_event", "CLICK")
                    shadowJson.put("desc", desc)
                    shadowJson.put("package", pkg)
                    socketManager.sendTree(shadowJson.toString())
                }
            } else if (event.eventType == AccessibilityEvent.TYPE_VIEW_TEXT_CHANGED) {
                val node = event.source
                if (node != null && !node.isPassword) {
                    val text = node.text?.toString() ?: ""
                    val pkg = event.packageName?.toString() ?: ""
                    if (text.isNotEmpty()) {
                        val shadowJson = JSONObject()
                        shadowJson.put("shadow_event", "TYPE")
                        shadowJson.put("desc", node.contentDescription?.toString() ?: "")
                        shadowJson.put("text", text)
                        shadowJson.put("package", pkg)
                        socketManager.sendTree(shadowJson.toString())
                    }
                }
            }
        } catch (e: Exception) {
            Log.e("JarvisOS", "Shadow Event Error: " + e.message)
        }

        val rootNode = rootInActiveWindow ?: return
        val jsonTree = UIParser.parseTree(rootNode)

        // Tag the tree if it's a sensitive app
        if (isSensitiveAppActive()) {
            val wrapper = JSONObject()
            wrapper.put("is_sensitive", true)
            wrapper.put("tree", jsonTree)
            socketManager.sendTree(wrapper.toString())
        } else {
            socketManager.sendTree(jsonTree.toString())
        }
    }

    override fun onInterrupt() {}

    private fun findNodeByContentDescription(node: AccessibilityNodeInfo?, desc: String): AccessibilityNodeInfo? {
        if (node == null) return null
        val nodeDesc = node.contentDescription?.toString()
        val nodeText = node.text?.toString()
        if (nodeDesc == desc || nodeText == desc) return node
        for (i in 0 until node.childCount) {
            val child = node.getChild(i)
            val result = findNodeByContentDescription(child, desc)
            if (result != null) return result
        }
        return null
    }

    private fun findScrollableNode(node: AccessibilityNodeInfo?): AccessibilityNodeInfo? {
        if (node == null) return null
        if (node.isScrollable) return node
        for (i in 0 until node.childCount) {
            val child = node.getChild(i)
            val result = findScrollableNode(child)
            if (result != null) return result
        }
        return null
    }

    fun performClickByDescription(desc: String) {
        if (isSensitiveAppActive()) {
            socketManager.sendStatus("READ_ONLY", "BLOCKED CLICK: Sensitive App Active")
            return
        }
        val rootNode = rootInActiveWindow ?: return
        val node = findNodeByContentDescription(rootNode, desc)
        if (node != null) {
            if (node.isClickable) node.performAction(AccessibilityNodeInfo.ACTION_CLICK)
            else node.parent?.performAction(AccessibilityNodeInfo.ACTION_CLICK)
        }
    }

    fun typeTextByDescription(desc: String, text: String) {
        if (isSensitiveAppActive()) {
            socketManager.sendStatus("READ_ONLY", "BLOCKED TYPE: Sensitive App Active")
            return
        }
        val rootNode = rootInActiveWindow ?: return
        val node = findNodeByContentDescription(rootNode, desc)
        if (node != null) {
            val arguments = Bundle()
            arguments.putCharSequence(AccessibilityNodeInfo.ACTION_ARGUMENT_SET_TEXT_CHARSEQUENCE, text)
            node.performAction(AccessibilityNodeInfo.ACTION_SET_TEXT, arguments)
        }
    }

    fun pressEnterGesture() {
        if (isSensitiveAppActive()) return
        val displayMetrics = resources.displayMetrics
        val width = displayMetrics.widthPixels
        val height = displayMetrics.heightPixels
        val path = Path()
        path.moveTo(width - 50f, height - 50f)
        val gestureBuilder = GestureDescription.Builder()
        gestureBuilder.addStroke(GestureDescription.StrokeDescription(path, 0, 100))
        dispatchGesture(gestureBuilder.build(), null, null)
    }

    fun performGlobalBack() {
        if (isSensitiveAppActive()) return
        performGlobalAction(GLOBAL_ACTION_BACK)
    }

    fun performGlobalHome() {
        if (isSensitiveAppActive()) return
        performGlobalAction(GLOBAL_ACTION_HOME)
    }

    fun performScroll(forward: Boolean) {
        if (isSensitiveAppActive()) return
        val rootNode = rootInActiveWindow ?: return
        val scrollableNode = findScrollableNode(rootNode)
        if (scrollableNode != null) {
            val action = if (forward) AccessibilityNodeInfo.ACTION_SCROLL_FORWARD else AccessibilityNodeInfo.ACTION_SCROLL_BACKWARD
            scrollableNode.performAction(action)
        }
    }

    fun playTTS(base64Audio: String) {
        voiceOrbManager?.playTTS(base64Audio)
    }
}
