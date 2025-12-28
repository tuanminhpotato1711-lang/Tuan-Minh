import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "html_template", "BT2.html")
if not os.path.exists(HTML_PATH):
    print("❌ Không tìm thấy file:", HTML_PATH)
else:
    print("✅ Đã tìm thấy file:", HTML_PATH)
with open(HTML_PATH, "r", encoding="utf-8") as f:
    html_content = f.read()
print("📄 Đọc HTML thành công!")