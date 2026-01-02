import win32gui
import win32ui
import win32con
import cv2
import numpy as np
import os

GAME_TITLE = "QQ游戏 - 四国军棋"
TEMPLATE_DIR = "templates"

def get_chess_window():
    """获取四国军棋窗口句柄"""
    def callback(handle, extra):
        if GAME_TITLE in win32gui.GetWindowText(handle):
            extra.append(handle)
        return True
    handles = []
    win32gui.EnumWindows(callback, handles)
    return handles[0] if handles else None

def capture_window(hwnd):
    """后台捕获窗口图像"""
    left, top, right, bottom = win32gui.GetWindowRect(hwnd)
    width = right - left
    height = bottom - top

    hwnd_dc = win32gui.GetWindowDC(hwnd)
    mfc_dc = win32ui.CreateDCFromHandle(hwnd_dc)
    save_dc = mfc_dc.CreateCompatibleDC()
    save_bitmap = win32ui.CreateBitmap()
    save_bitmap.CreateCompatibleBitmap(mfc_dc, width, height)
    save_dc.SelectObject(save_bitmap)
    save_dc.BitBlt((0,0), (width,height), mfc_dc, (0,0), win32con.SRCCOPY)

    signed_ints = save_bitmap.GetBitmapBits(True)
    img = np.frombuffer(signed_ints, dtype='uint8')
    img.shape = (height, width, 4)
    img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)

    # 释放资源
    win32gui.DeleteObject(save_bitmap.GetHandle())
    save_dc.DeleteDC()
    mfc_dc.DeleteDC()
    win32gui.ReleaseDC(hwnd, hwnd_dc)
    return img

def generate_templates():
    """自动生成棋子模板"""
    if not os.path.exists(TEMPLATE_DIR):
        os.makedirs(TEMPLATE_DIR)
    
    hwnd = get_chess_window()
    if not hwnd:
        print("❌ 未找到四国军棋窗口，请先启动游戏！")
        return
    
    print("✅ 已找到游戏窗口，正在生成模板...")
    img = capture_window(hwnd)
    
    # 棋子位置配置（根据你的游戏界面调整坐标）
    # 格式：(棋子名称, x坐标, y坐标, 宽度, 高度)
    piece_positions = [
        ("司令_红", 100, 50, 50, 50),
        ("军长_红", 160, 50, 50, 50),
        ("师长_红", 220, 50, 50, 50),
        ("旅长_红", 280, 50, 50, 50),
        ("团长_红", 340, 50, 50, 50),
        ("营长_红", 400, 50, 50, 50),
        ("连长_红", 460, 50, 50, 50),
        ("排长_红", 520, 50, 50, 50),
        ("工兵_红", 580, 50, 50, 50),
        ("军旗_红", 640, 50, 50, 50),
        ("地雷_红", 700, 50, 50, 50),
    ]

    for name, x, y, w, h in piece_positions:
        piece_img = img[y:y+h, x:x+w]
        cv2.imwrite(os.path.join(TEMPLATE_DIR, f"{name}.png"), piece_img)
        print(f"✅ 生成模板: {name}.png")

if __name__ == "__main__":
    generate_templates()