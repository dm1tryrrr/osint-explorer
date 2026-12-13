
[app]

# Название приложения
title = OSINT Explorer

# Имя пакета
package.name = osint_explorer
package.domain = com.dm1tryrrr

# Папка с исходным кодом
source.dir = .

# Типы файлов приложения
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,txt,xml

# Версия
version = 1.0.0

# Зависимости Python
requirements = python3,kivy

# Ориентация экрана
orientation = portrait

# Полноэкранный режим
fullscreen = 0

# Android permissions
android.permissions = INTERNET,ACCESS_NETWORK_STATE

# Android SDK
android.accept_sdk_license = True
android.api = 35
android.minapi = 23
android.build_tools_version = 35.0.0

# Архитектуры
android.archs = arm64-v8a, armeabi-v7a

# Android NDK
android.ndk_api = 23

# Сборка APK
android.debug_artifact = apk

# Настройки логирования
log_level = 2

# Конфигурация сборки
[buildozer]

warn_on_root = 1
