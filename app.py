import os
from http.server import BaseHTTPRequestHandler, HTTPServer

HTML_PAGE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>لوحة ألوان - شبكة المسيمير نت</title>
  <style>
    * { box-sizing: border-box; font-family: Tahoma, Arial, sans-serif; }
    body {
      margin: 0;
      min-height: 100vh;
      background: linear-gradient(135deg, #0f172a, #1d4ed8, #0ea5e9);
      color: #fff;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }
    .card {
      width: 100%;
      max-width: 460px;
      background: rgba(15, 23, 42, 0.85);
      border: 1px solid rgba(255, 255, 255, 0.2);
      border-radius: 18px;
      padding: 24px;
      box-shadow: 0 20px 45px rgba(0, 0, 0, 0.35);
    }
    h1 { margin: 0 0 8px; font-size: 22px; color: #38bdf8; }
    p { margin: 0 0 18px; color: #e2e8f0; font-size: 14px; }
    .swatches {
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 12px;
      margin-bottom: 18px;
    }
    .box {
      padding: 16px;
      border-radius: 12px;
      font-weight: bold;
      text-align: center;
      color: #0f172a;
    }
    .c1 { background: #22c55e; }
    .c2 { background: #f59e0b; }
    .c3 { background: #ec4899; color: #fff; }
    .c4 { background: #a855f7; color: #fff; }
    button {
      width: 100%;
      padding: 12px;
      border: 0;
      border-radius: 10px;
      background: #38bdf8;
      color: #0f172a;
      font-weight: bold;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <div class="card">
    <h1>شغال بالألوان على Render</h1>
    <p>اختبار ناجح لصفحة HTML داخل Python</p>
    <div class="swatches">
      <div class="box c1">أخضر</div>
      <div class="box c2">برتقالي</div>
      <div class="box c3">وردي</div>
      <div class="box c4">بنفسجي</div>
    </div>
    <button onclick="document.body.style.background='linear-gradient(135deg,#111827,#059669,#10b981)'">تغيير الخلفية</button>
  </div>
</body>
</html>
"""

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = HTML_PAGE.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    HTTPServer(("0.0.0.0", port), Handler).serve_forever()
