#!/usr/bin/env python3
import os
import random
import time
import tkinter as tk
from PIL import Image, ImageTk
import subprocess
import sys
import signal  # <-- импортируем модуль

# --- Игнорируем Ctrl+C ---
signal.signal(signal.SIGINT, signal.SIG_IGN)

# --- Конфигурация ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_EXTS = ('.png', '.jpg', '.jpeg', '.gif', '.bmp')
VIDEO_FILE = os.path.join(SCRIPT_DIR, 'video.mp4')

images = [os.path.join(SCRIPT_DIR, f) for f in os.listdir(SCRIPT_DIR) if f.lower().endswith(IMAGE_EXTS)]

DELAY_BETWEEN_WINDOWS = 0.20
FLOOD_DURATION = 10

# Получаем время ожидания из аргументов командной строки
try:
    if len(sys.argv) > 1:
        WAIT_BEFORE_START = int(sys.argv[1])
    else:
        WAIT_BEFORE_START = 60
except ValueError:
    WAIT_BEFORE_START = 60

windows = []

def create_window(root_element):
    if not images: return
    try:
        win = tk.Toplevel(root_element)
        win.attributes("-topmost", True)
        win.overrideredirect(True)
        
        img_path = random.choice(images)
        img = Image.open(img_path)
        w, h = random.randint(200, 500), random.randint(200, 500)
        img = img.resize((w, h), Image.Resampling.LANCZOS)
        
        photo = ImageTk.PhotoImage(img)
        label = tk.Label(win, image=photo, bd=0)
        label.image = photo 
        label.pack()
        
        x = random.randint(0, root_element.winfo_screenwidth() - w)
        y = random.randint(0, root_element.winfo_screenheight() - h)
        win.geometry(f"{w}x{h}+{x}+{y}")
        win.lift()
        windows.append(win)
    except:
        pass

def cleanup_and_play(root_element):
    for win in windows:
        try: win.destroy()
        except: pass
    root_element.update()
    root_element.withdraw()
    
    print("🎬 Видео...")
    subprocess.run([
        'ffplay', '-fs', '-alwaysontop', '-noborder', 
        '-sync', 'audio', '-autoexit', '-framedrop', VIDEO_FILE
    ])
    os._exit(0)

def start_chaos():
    root = tk.Tk()
    root.withdraw()
    
    start_time = time.time()
    while time.time() - start_time < FLOOD_DURATION:
        create_window(root)
        root.update()
        time.sleep(DELAY_BETWEEN_WINDOWS)
    
    cleanup_and_play(root)

if __name__ == "__main__":
    print(f"✅ Таймер установлен на {WAIT_BEFORE_START} секунд.")
    time.sleep(WAIT_BEFORE_START)
    start_chaos()
