[app]
title = GongCheng Auto
package.name = gongcheng
package.domain = org.gongcheng
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,txt,bat
version = 0.1

# 不包含复杂的 paddleocr/rapidocr, 仅包含客户端所需的轻量库
requirements = python3,flet,pillow,numpy,opencv,requests,airtest

# 允许编译 native 代码
p4a.branch = master
p4a.bootstrap = sdl2

orientation = landscape
android.archs = arm64-v8a
fullscreen = 1
android.permissions = INTERNET,ACCESS_NETWORK_STATE,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,WAKE_LOCK
android.api = 31
android.minapi = 21
android.sdk_build_tools_version = 31.0.0
android.ndk = 23b
android.wakelock = True
android.enable_androidx = True

# 接受 SDK 协议
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
