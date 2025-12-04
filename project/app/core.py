"""
应用核心配置模块
"""
import os
from flask import Flask
from datetime import timedelta
from dotenv import load_dotenv
from .models import db
from .auth import init_login_manager

# 加载环境变量
load_dotenv()

def create_app(config_name=None):
    """
    创建Flask应用实例
    
    Args:
        config_name: 配置名称（development, production, testing）
    
    Returns:
        Flask应用实例
    """
    # 创建Flask应用实例，指定正确的模板文件夹路径
    app = Flask(__name__, template_folder='../templates')
    
    # 配置应用
    configure_app(app, config_name)
    
    # 初始化扩展
    initialize_extensions(app)
    
    # 初始化登录管理器
    init_login_manager(app)
    
    # 注册蓝图
    register_blueprints(app)
    
    # 配置错误处理
    configure_error_handlers(app)
    
    return app

def configure_app(app, config_name):
    """
    配置应用
    """
    # 基础配置
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev_secret_key')
    app.config['DEBUG'] = os.getenv('DEBUG', 'True').lower() == 'true'
    
    # 数据库配置 - 使用SQLite
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///yuqing_db.sqlite'
    # 禁用SQLAlchemy事件系统，提高性能
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Flask-Login配置
    app.config['REMEMBER_COOKIE_DURATION'] = timedelta(days=7)
    
    # 根据配置名称加载特定配置
    if config_name == 'production':
        app.config['DEBUG'] = False

def initialize_extensions(app):
    """
    初始化扩展
    """
    # 初始化数据库
    db.init_app(app)
    
    # 其他扩展初始化
    # from flask_migrate import Migrate
    # migrate = Migrate(app, db)

def register_blueprints(app):
    """
    注册蓝图
    """
    from .views import views
    from .api import api
    from .auth import auth
    from .admin import admin
    
    app.register_blueprint(views, url_prefix='/')
    app.register_blueprint(api, url_prefix='/api')
    app.register_blueprint(auth, url_prefix='/auth')
    app.register_blueprint(admin, url_prefix='/admin')

def configure_error_handlers(app):
    """
    配置错误处理
    """
    @app.errorhandler(404)
    def page_not_found(error):
        return {"error": "页面不存在"}, 404
    
    @app.errorhandler(500)
    def internal_server_error(error):
        return {"error": "服务器内部错误"}, 500