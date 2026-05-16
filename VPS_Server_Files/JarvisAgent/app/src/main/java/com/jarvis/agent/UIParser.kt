package com.jarvis.agent

import android.view.accessibility.AccessibilityNodeInfo
import org.json.JSONArray
import org.json.JSONObject

object UIParser {
    fun parseTree(rootNode: AccessibilityNodeInfo?): String {
        if (rootNode == null) return "{}"
        val rootJson = traverseNode(rootNode)
        return rootJson.toString()
    }

    private fun traverseNode(node: AccessibilityNodeInfo): JSONObject {
        val json = JSONObject()
        json.put("class", node.className)
        json.put("id", node.viewIdResourceName ?: "")
        json.put("text", node.text?.toString() ?: "")
        json.put("contentDescription", node.contentDescription?.toString() ?: "")
        json.put("clickable", node.isClickable)
        json.put("scrollable", node.isScrollable)
        
        val children = JSONArray()
        for (i in 0 until node.childCount) {
            val child = node.getChild(i)
            if (child != null) {
                children.put(traverseNode(child))
                child.recycle()
            }
        }
        if (children.length() > 0) {
            json.put("children", children)
        }
        return json
    }
}
