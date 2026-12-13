
[app]

title = OSINT EXPLORER 2.0

package.name = osint_explorer
package.domain = com.dm1tryrrr

source.dir = .
source.include_exts = py,kv,png,jpg,jpeg,atlas,json,txt

version = 2.0.0

requirements = python3,kivy

orientation = portrait
fullscreen = 0

# Разрешение на открытие интернет-ресурсов
android.permissions = INTERNET

# Android SDK
android.accept_sdk_license = True
android.api = 35
android.minapi = 23
android.ndk_api = 23

# Стабильная версия Build Tools
android.build_tools_version = 35.0.0

# Архитектуры Android
android.archs = arm64-v8a, armeabi-v7a

# Формат сборки
android.debug_artifact = apk

# Настройки приложения
android.private_storage = True
android.allow_backup = False

# Логирование
log_level = 2

[buildozer]

warn_on_root = 1
