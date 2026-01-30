from fastapi import FastAPI
from sqlalchemy import create_all_engine # 這行通常簡寫為 create_engine
import os

app = FastAPI()

# 這裡先暫時寫死，之後部署到 Render 要改用環境變數
DATABASE_URL = "Supabase連線字串"

@app.get("/")
def read_root():
    return {"status": "後端運作中", "database": "已連線至 Supabase"}

# 啟動命令: uvicorn main:app --reload