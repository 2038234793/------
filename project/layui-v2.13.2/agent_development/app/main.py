from fastapi import FastAPI
from dotenv import load_dotenv
import os

# 加载环境变量
load_dotenv()

# 创建FastAPI应用
app = FastAPI(title="智能体开发框架", description="AI Agent Development Framework")

@app.get("/")
def read_root():
    return {"message": "智能体开发框架服务正在运行"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("APP_PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)