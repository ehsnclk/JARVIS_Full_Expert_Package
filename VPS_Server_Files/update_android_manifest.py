import os
filepath = '/home/ubuntu/JarvisAgent/app/src/main/AndroidManifest.xml'
with open(filepath, 'r') as f: content = f.read()

old_perms = '''    <uses-permission android:name="android.permission.READ_CALL_LOG" />'''
new_perms = '''    <uses-permission android:name="android.permission.READ_CALL_LOG" />
    <uses-permission android:name="android.permission.RECORD_AUDIO" />
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW" />'''
content = content.replace(old_perms, new_perms)

with open(filepath, 'w') as f: f.write(content)
print('Manifest updated.')
