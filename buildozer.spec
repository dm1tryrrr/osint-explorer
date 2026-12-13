
[app]

title = OSINT Explorer
package.name = osint_explorer
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,jpeg,kv,atlas

version = 2.0

orientation = portrait
fullscreen = 0

requirements = python3,kivy

android.permissions = INTERNET
android.api = 35
android.minapi = 23
android.ndk_api = 23
android.archs = arm64-v8a
android.build_tools_version = 35.0.0

p4a.bootstrap = sdl2

[buildozer]

log_level = 2
warn_on_root = 1
