import os
from fastapi import FastAPI
from sqlalchemy import create_engine
from dotenv import load_dotenv  # 新增這行


load_dotenv()                             # 載入 .env 檔案中的變數
DATABASE_URL = os.getenv("DATABASE_URL")  # 從環境變數讀取"Supabase連線字串"，若讀不到則為 None
if not DATABASE_URL:                      # 檢查是否有抓到變數，避免程式崩潰
    raise ValueError("找不到 DATABASE_URL 環境變數，請檢查 .env 檔案")
    
    
app = FastAPI()
engine = create_engine(DATABASE_URL)

@app.get("/")
def read_root():
    return {"status": "後端運作中123", "database": "已連線至 Supabase"}

# 啟動命令: uvicorn main:app --reload