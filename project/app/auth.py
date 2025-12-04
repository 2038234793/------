from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from werkzeug.security import check_password_hash
from app.models import User, db
from functools import wraps
from datetime import datetime
import os

auth = Blueprint('auth', __name__, url_prefix='/auth')
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message = '请先登录'

@login_manager.user_loader
def load_user(user_id):
    """
    从用户ID加载用户对象
    """
    return User.query.get(int(user_id))

def init_login_manager(app):
    """
    初始化登录管理器
    """
    login_manager.init_app(app)

@auth.route('/login', methods=['GET', 'POST'])
def login():
    """
    用户登录
    """
    # 如果用户已登录，重定向到首页
    if current_user.is_authenticated:
        return redirect(url_for('views.index'))
    
    if request.method == 'POST':
        # 获取表单数据
        username = request.form.get('username')
        password = request.form.get('password')
        
        # 验证表单数据
        if not username or not password:
            return {'code': 1, 'msg': '用户名和密码不能为空'}
        
        # 查询用户
        user = User.query.filter_by(username=username).first()
        
        # 验证用户和密码
        if not user or not user.check_password(password):
            return {'code': 1, 'msg': '用户名或密码错误'}
        
        # 登录用户
        login_user(user)
        
        # 记录登录信息
        user.update_login_info()
        
        # 返回成功信息
        return {'code': 0, 'msg': '登录成功', 'url': url_for('views.index')}
    
    # GET请求，渲染登录页面
    return render_template('auth/login.html')

@auth.route('/logout')
@login_required
def logout():
    """
    用户登出
    """
    logout_user()
    return redirect(url_for('auth.login'))

def check_permission(required_role=None):
    """
    检查用户权限的装饰器
    """
    def decorator(f):
        @wraps(f)
        @login_required
        def decorated_function(*args, **kwargs):
            # 检查角色权限
            if required_role and current_user.role.name != required_role:
                flash('您没有权限访问该页面', 'error')
                return redirect(url_for('views.index'))
            return f(*args, **kwargs)
        return decorated_function
    return decorator