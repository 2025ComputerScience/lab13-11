import pytesseract
from PIL import Image
from google.colab import files

print("請上傳包含英文數字的圖片 (例如: forty-five)")
uploaded = files.upload()

for fn in uploaded.keys():
    # 開啟圖片
    image = Image.open(fn)

    # 進行 OCR 辨識
    # lang='eng' 表示辨識英文
    # psm 7 表示假設圖片是「單行文字」，適合辨識單詞或短句
    text = pytesseract.image_to_string(image, lang='eng', config='--psm 7')

    print("-" * 40)
    print(f"檔案: {fn}")
    print(f"OCR 辨識結果: {text.strip()}")
    print("-" * 40)