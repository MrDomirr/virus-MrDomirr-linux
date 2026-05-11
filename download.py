#!/usr/bin/env python3
import subprocess
import sys
import importlib

# ===== СПИСОК НУЖНЫХ БИБЛИОТЕК =====
REQUIRED_PACKAGES = {
    'PIL': 'pillow',
    'pynput': 'pynput'
}
# ===================================

def install_package(package_name):
    """Устанавливает пакет через pip"""
    print(f"📦 Устанавливаю {package_name}...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package_name])
        print(f"✅ {package_name} установлен")
        return True
    except subprocess.CalledProcessError:
        print(f"❌ Не удалось установить {package_name}")
        return False

def check_and_install_packages():
    # Проверяем tkinter отдельно
    try:
        import tkinter
        print("✓ tkinter уже установлен")
    except ImportError:
        print("⚠️ tkinter не найден!")
        print("   Для установки выполните в терминале:")
        print("   sudo apt install python3-tk -y")

    # Проверяем остальные библиотеки
    for module, package in REQUIRED_PACKAGES.items():
        try:
            importlib.import_module(module)
            print(f"✓ {module} уже установлен")
        except ImportError:
            print(f"⚠️ {module} не найден, пытаемся установить {package}...")
            install_package(package)

if __name__ == "__main__":
    print("🔍 Проверка и установка необходимых библиотек...")
    check_and_install_packages()
    print("✅ Все библиотеки проверены/установлены!")