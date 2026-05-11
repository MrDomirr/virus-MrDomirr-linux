#!/bin/bash

# Путь к виртуальному окружению
VENV_PATH="./venv"

# Проверка и установка зависимостей
echo "📦 Проверка системы..."
sudo apt update && sudo apt install -y python3-pip python3-venv ffmpeg python3-tk

if [ ! -d "$VENV_PATH" ]; then
    echo "🌐 Создание окружения..."
    python3 -m venv venv
fi

source venv/bin/activate

echo "📦 Обновление библиотек..."
pip install --upgrade pip
pip install pillow pynput

echo "------------------------------------------------"
read -p "⏱️ Через сколько секунд начать прикол? (например, 10): " USER_DELAY
echo "------------------------------------------------"
echo "ИНСТРУКЦИЯ:"
echo "1. Сверни окно терминала (НЕ ЗАКРЫВАЙ)."
echo "2. Через $USER_DELAY сек. начнется магия."
echo "------------------------------------------------"

# Запускаем и передаем время задержки аргументом
python3 OsUpdate.py "$USER_DELAY"

