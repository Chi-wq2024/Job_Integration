# 使用 Node 建置環境
FROM node:18-alpine AS build

WORKDIR /app

# 複製 package.json 和 package-lock.json，安裝依賴
COPY package.json package-lock.json ./
RUN npm install

# 複製專案檔案並 build
COPY . .
RUN npm run build   # build 出 build/ 目錄

# 安裝 serve 用來測試靜態檔
RUN npm install -g serve
EXPOSE 3000

# 啟動 serve 提供 build/ 靜態檔案
CMD ["serve", "-s", "build", "-l", "3000"]