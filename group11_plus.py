import pytesseract
from PIL import Image
from google.colab import files

print("請上傳中英文混合的圖片 (例如: Merry Christmas 祝你聖誕快樂)")
uploaded = files.upload()

for fn in uploaded.keys():
    image = Image.open(fn)

    # 關鍵修改：lang='chi_tra+eng'
    # 這代表同時使用 繁體中文庫 與 英文庫 進行辨識
    # psm 6 表示假設是一個統一的文本塊
    text = pytesseract.image_to_string(image, lang='chi_tra+eng', config='--psm 6')

    print("-" * 40)
    print(f"檔案: {fn}")
    print(f"中英混合辨識結果:\n{text.strip()}")
    print("-" * 40)