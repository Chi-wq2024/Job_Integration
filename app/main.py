from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# 🚨 匯入定義了所有 /jobs 相關路由的 APIRouter 實例 🚨
from app.apis.jobs import router as jobs_router 

# 應用程式實例
app = FastAPI(title="Job Integration API")

# 註冊 CORS 中介軟體 (保持不變)
origins = ["*", "http://127.0.0.1:8000", "http://localhost:8000"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 🚨 關鍵修正：引入 jobs_router，並設置正確的前綴 /api
# 完整路徑將是：/api + /jobs (來自 jobs_router 內部的 prefix)
# 如果您的前端呼叫 /api/jobs/search，這裡應該只需要 prefix="/api"
app.include_router(jobs_router, prefix="/api", tags=["jobs"]) 

# 這裡不應該再有任何 @router.get 的定義！