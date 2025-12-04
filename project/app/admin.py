from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app.auth import check_permission
from app.models import User, Role, SystemSetting, db
import json

admin = Blueprint('admin', __name__, url_prefix='/admin')

@admin.route('/')
@login_required
@check_permission('管理员')
def admin_index():
    """
    后台管理首页
    """
    return render_template('admin/index.html', current_user=current_user)

@admin.route('/users')
@login_required
@check_permission('管理员')
def user_management():
    """
    用户管理页面
    """
    # 获取所有用户
    users = User.query.all()
    # 获取所有角色
    roles = Role.query.all()
    return render_template('admin/users.html', users=users, roles=roles, current_user=current_user)

@admin.route('/roles')
@login_required
@check_permission('管理员')
def role_management():
    """
    角色管理页面
    """
    # 获取所有角色
    roles = Role.query.all()
    return render_template('admin/roles.html', roles=roles, current_user=current_user)

@admin.route('/settings')
@login_required
@check_permission('管理员')
def system_settings():
    """
    系统设置页面
    """
    # 获取系统设置，如果不存在则创建默认设置
    setting = SystemSetting.query.first()
    if not setting:
        setting = SystemSetting(
            app_name='政企智能舆情分析报告生成智能体应用系统',
            description='基于人工智能技术的政企舆情分析与报告生成系统'
        )
        db.session.add(setting)
        db.session.commit()
    return render_template('admin/settings.html', setting=setting, current_user=current_user)

# API接口：用户管理相关
@admin.route('/api/users', methods=['POST'])
@login_required
@check_permission('管理员')
def add_user():
    """
    添加用户
    """
    try:
        data = request.get_json()
        
        # 检查用户名是否已存在
        if User.query.filter_by(username=data['username']).first():
            return jsonify({'code': 1, 'msg': '用户名已存在'})
        
        # 创建新用户
        user = User(
            username=data['username'],
            real_name=data['real_name'],
            email=data['email'],
            phone=data['phone'],
            role_id=data['role_id']
        )
        user.set_password(data['password'])
        
        db.session.add(user)
        db.session.commit()
        
        return jsonify({'code': 0, 'msg': '用户创建成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'创建用户失败: {str(e)}'})

@admin.route('/api/users/<int:user_id>', methods=['PUT'])
@login_required
@check_permission('管理员')
def update_user(user_id):
    """
    更新用户信息
    """
    try:
        data = request.get_json()
        user = User.query.get_or_404(user_id)
        
        # 不允许修改管理员的角色
        if user.id == 1 and data.get('role_id') and data['role_id'] != user.role_id:
            return jsonify({'code': 1, 'msg': '不能修改超级管理员的角色'})
        
        # 更新用户信息
        user.real_name = data['real_name']
        user.email = data['email']
        user.phone = data['phone']
        user.role_id = data['role_id']
        
        # 如果有密码更新
        if data.get('password'):
            user.set_password(data['password'])
        
        db.session.commit()
        return jsonify({'code': 0, 'msg': '用户信息更新成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'更新用户失败: {str(e)}'})

@admin.route('/api/users/<int:user_id>', methods=['DELETE'])
@login_required
@check_permission('管理员')
def delete_user(user_id):
    """
    删除用户
    """
    try:
        # 不允许删除自己或超级管理员
        if user_id == current_user.id or user_id == 1:
            return jsonify({'code': 1, 'msg': '不能删除当前用户或超级管理员'})
        
        user = User.query.get_or_404(user_id)
        db.session.delete(user)
        db.session.commit()
        return jsonify({'code': 0, 'msg': '用户删除成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'删除用户失败: {str(e)}'})

# API接口：角色管理相关
@admin.route('/api/roles', methods=['POST'])
@login_required
@check_permission('管理员')
def add_role():
    """
    添加角色
    """
    try:
        data = request.get_json()
        
        # 检查角色名是否已存在
        if Role.query.filter_by(name=data['name']).first():
            return jsonify({'code': 1, 'msg': '角色名已存在'})
        
        # 创建新角色
        role = Role(
            name=data['name'],
            description=data['description']
        )
        
        db.session.add(role)
        db.session.commit()
        
        return jsonify({'code': 0, 'msg': '角色创建成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'创建角色失败: {str(e)}'})

@admin.route('/api/roles/<int:role_id>', methods=['PUT'])
@login_required
@check_permission('管理员')
def update_role(role_id):
    """
    更新角色信息
    """
    try:
        data = request.get_json()
        role = Role.query.get_or_404(role_id)
        
        # 不允许修改管理员角色
        if role_id == 1:
            return jsonify({'code': 1, 'msg': '不能修改管理员角色'})
        
        # 检查角色名是否已存在（排除当前角色）
        if Role.query.filter_by(name=data['name']).filter(Role.id != role_id).first():
            return jsonify({'code': 1, 'msg': '角色名已存在'})
        
        # 更新角色信息
        role.name = data['name']
        role.description = data['description']
        
        db.session.commit()
        return jsonify({'code': 0, 'msg': '角色信息更新成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'更新角色失败: {str(e)}'})

@admin.route('/api/roles/<int:role_id>', methods=['DELETE'])
@login_required
@check_permission('管理员')
def delete_role(role_id):
    """
    删除角色
    """
    try:
        # 不允许删除管理员角色
        if role_id == 1:
            return jsonify({'code': 1, 'msg': '不能删除管理员角色'})
        
        # 检查是否有用户使用该角色
        if User.query.filter_by(role_id=role_id).count() > 0:
            return jsonify({'code': 1, 'msg': '该角色下还有用户，无法删除'})
        
        role = Role.query.get_or_404(role_id)
        db.session.delete(role)
        db.session.commit()
        return jsonify({'code': 0, 'msg': '角色删除成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'删除角色失败: {str(e)}'})

# API接口：系统设置相关
@admin.route('/api/settings', methods=['POST'])
@login_required
@check_permission('管理员')
def update_settings():
    """
    更新系统设置
    """
    try:
        # 获取表单数据
        data = request.form
        setting = SystemSetting.query.first()
        
        if not setting:
            setting = SystemSetting()
            db.session.add(setting)
        
        # 更新系统设置
        setting.app_name = data.get('app_name', setting.app_name)
        setting.description = data.get('app_description', setting.description)
        
        # 处理Logo文件上传
        if 'logo_file' in request.files:
            file = request.files['logo_file']
            if file.filename:
                # 保存文件到静态目录
                import os
                from werkzeug.utils import secure_filename
                
                # 确保上传目录存在
                upload_dir = os.path.join(os.getcwd(), 'static', 'uploads', 'logos')
                os.makedirs(upload_dir, exist_ok=True)
                
                # 保存文件
                filename = secure_filename(file.filename)
                filepath = os.path.join(upload_dir, filename)
                file.save(filepath)
                
                # 更新Logo路径
                setting.logo_url = f'/static/uploads/logos/{filename}'
        
        db.session.commit()
        return jsonify({'code': 0, 'msg': '系统设置更新成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'更新系统设置失败: {str(e)}'})

# API接口：修改密码
@admin.route('/api/users/change-password', methods=['POST'])
@login_required
def change_password():
    """
    修改当前用户密码
    """
    try:
        data = request.get_json()
        
        # 获取当前用户
        user = current_user
        
        # 验证原密码
        if not user.check_password(data['old_password']):
            return jsonify({'code': 1, 'msg': '原密码错误'})
        
        # 设置新密码
        user.set_password(data['new_password'])
        db.session.commit()
        
        return jsonify({'code': 0, 'msg': '密码修改成功'})
    except Exception as e:
        db.session.rollback()
        return jsonify({'code': 1, 'msg': f'修改密码失败: {str(e)}'})