import os
import cv2
import numpy as np
from config import TEMPLATE_DIR, MATCH_THRESHOLD

def load_templates():
    """加载棋子模板库"""
    templates = {}
    if not os.path.exists(TEMPLATE_DIR):
        print(f"❌ 模板目录 {TEMPLATE_DIR} 不存在！")
        return templates
    
    for filename in os.listdir(TEMPLATE_DIR):
        if filename.endswith(".png"):
            piece_name = os.path.splitext(filename)[0]
            template = cv2.imread(os.path.join(TEMPLATE_DIR, filename))
            templates[piece_name] = template
    print(f"✅ 加载模板数量: {len(templates)}")
    return templates

def match_piece(piece_img, templates):
    """模板匹配识别棋子"""
    max_val = 0
    best_match = "未知"
    for name, template in templates.items():
        # 调整模板大小与棋子区域一致
        template = cv2.resize(template, (piece_img.shape[1], piece_img.shape[0]))
        # 执行模板匹配
        res = cv2.matchTemplate(piece_img, template, cv2.TM_CCOEFF_NORMED)
        _, current_val, _, _ = cv2.minMaxLoc(res)
        # 更新最佳匹配
        if current_val > max_val and current_val > MATCH_THRESHOLD:
            max_val = current_val
            best_match = name
    return best_match