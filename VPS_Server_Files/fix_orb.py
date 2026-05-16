import os
filepath = '/home/ubuntu/JarvisAgent/app/src/main/java/com/jarvis/agent/VoiceOrbManager.kt'
with open(filepath, 'r') as f: content = f.read()

old_type = '''            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY else WindowManager.LayoutParams.TYPE_PHONE,'''
new_type = '''            WindowManager.LayoutParams.TYPE_ACCESSIBILITY_OVERLAY,'''

content = content.replace(old_type, new_type)

with open(filepath, 'w') as f: f.write(content)
print('Fixed Orb Window Type.')
