"""
项目启动入口
用于开发环境启动Flask应用
"""
import os
from app.core import create_app

# 创建Flask应用实例
app = create_app()

if __name__ == '__main__':
    # 获取端口号，修改为5002避免端口冲突
    port = int(os.getenv('PORT', 5002))
    
    # 启动应用
    app.run(
        host='0.0.0.0',  # 允许外部访问
        port=port,
        debug=app.config['DEBUG']
    )