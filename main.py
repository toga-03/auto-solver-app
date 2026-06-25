import time
import cv2
import numpy as np
import mss
import mss.tools
from ui_selector import select_area
from ai_solver import solve_problem
from web_server import start_server, update_answer

def capture_area_cv2(monitor, sct):
    sct_img = sct.grab(monitor)
    img = np.array(sct_img)
    img = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
    return img

def is_image_changed(img1, img2, threshold=5.0): 
    """Webテスト特化：文字自体の変化率を計算する絶対検知ver"""
    if img1 is None or img2 is None:
        return True 
        
    gray1 = cv2.cvtColor(img1, cv2.COLOR_BGR2GRAY)
    gray2 = cv2.cvtColor(img2, cv2.COLOR_BGR2GRAY)
    
    _, mask1 = cv2.threshold(gray1, 200, 255, cv2.THRESH_BINARY_INV)
    _, mask2 = cv2.threshold(gray2, 200, 255, cv2.THRESH_BINARY_INV)
    
    diff = cv2.absdiff(mask1, mask2)
    
    kernel = np.ones((3, 3), np.uint8)
    dilated_diff = cv2.dilate(diff, kernel, iterations=1)
    
    changed_pixels = np.count_nonzero(dilated_diff)
    
    text_pixels = np.count_nonzero(mask1)
    if text_pixels == 0:
        text_pixels = 1
        
    changed_ratio = (changed_pixels / text_pixels) * 100
    
    print(f"\r[監視中...] テキスト変化率: {changed_ratio:.1f}%", end="")
    
    return changed_ratio > threshold

def main():
    print("範囲選択UIを起動します...")
    box = select_area()
    if not box:
        print("範囲が選択されませんでした。終了します。")
        return

    monitor = {"top": box["y"], "left": box["x"], "width": box["width"], "height": box["height"]}
    print(f"\n監視を開始します！")
    print(f"終了するにはこのターミナルで [Ctrl + C] を押してください。")

    start_server()

    prev_img = None
    
    with mss.mss() as sct:
        try:
            while True:
                current_img = capture_area_cv2(monitor, sct)
                
                if is_image_changed(prev_img, current_img, threshold=5.0):
                    print("\n💡 画面の切り替わりを検知しました！AIに送信中...")
                    
                    cv2.imwrite("temp_question.png", current_img)
                    answer = solve_problem("temp_question.png")
                    
                    print("\n=== Claudeからの解答 ===")
                    print(answer)
                    print("=======================\n")
                    
                    update_answer(answer)
                    
                    print("次の問題を待機中...")
                    prev_img = current_img
                    time.sleep(3) 
                else:
                    time.sleep(1)
                    
        except KeyboardInterrupt:
            print("\n監視を安全に終了しました。")

if __name__ == "__main__":
    main()