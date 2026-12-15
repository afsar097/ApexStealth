[app]
title = Apex Stealth
package.name = apexstealth
package.domain = org.apex
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1

# Requirements: Isme pyjnius aur android bahut zaroori hai
requirements = python3, kivy, pyjnius, android, numpy

# Android Settings
android.api = 33
android.minapi = 21
android.sdk = 33
android.ndk = 25b
android.archs = arm64-v8a
android.permissions = INTERNET, WRITE_EXTERNAL_STORAGE, READ_EXTERNAL_STORAGE

# Sabse important: AndroidX Webkit dependency jo WebView ko chalayegi
android.gradle_dependencies = androidx.webkit:webkit:1.6.0

# Orientation
orientation = portrait

# Window
fullscreen = 1

# P4A (Python for Android) settings
p4a.branch = master

[buildozer]
log_level = 2
use_sdk = True
