# 1. 選擇 Python 映像檔
FROM python:3.11.3

# 2️. 設定工作目錄
WORKDIR /app

# 3️. 先複製 requirements（可利用 Docker cache）
COPY requirements.txt .

# 4️. 安裝 Python 套件
RUN pip install --no-cache-dir -r requirements.txt

# 5️. 複製整個 backend 程式碼
COPY . .

# 6️. 設定環境變數（production 常用）
ENV FLASK_ENV=production
ENV PYTHONUNBUFFERED=1

# 7️. 啟動 Flask（production 用 gunicorn）
CMD ["sh", "-c", "alembic upgrade head && gunicorn -w 4 -b 0.0.0.0:5000 app:app"]