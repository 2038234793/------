"""
数据库初始化脚本
用于创建数据库表和初始化基础数据
"""
import os
import sys
from app.core import create_app
from app.models import db, Topic, MonitorRule, Role, User, SystemSetting

def init_database():
    """
    初始化数据库
    创建所有表并添加初始数据
    """
    # 创建Flask应用实例
    app = create_app()
    
    with app.app_context():
        print("开始初始化数据库...")
        
        # 创建所有表
        print("创建数据库表...")
        db.create_all()
        print("数据库表创建完成")
        
        # 添加初始角色
        init_roles()
        
        # 添加初始用户
        init_users()
        
        # 添加初始系统设置
        init_system_settings()
        
        # 添加初始主题
        init_topics()
        
        # 添加初始监控规则
        init_monitor_rules()
        
        print("数据库初始化完成！")

def init_topics():
    """
    初始化主题数据
    """
    print("初始化主题数据...")
    
    # 检查是否已有主题数据
    if Topic.query.count() > 0:
        print("主题数据已存在，跳过初始化")
        return
    
    # 初始主题列表
    topics = [
        {'name': '政治', 'description': '政治相关的舆情信息'}, 
        {'name': '经济', 'description': '经济相关的舆情信息'},
        {'name': '社会', 'description': '社会相关的舆情信息'},
        {'name': '科技', 'description': '科技相关的舆情信息'},
        {'name': '教育', 'description': '教育相关的舆情信息'},
        {'name': '医疗', 'description': '医疗健康相关的舆情信息'},
        {'name': '体育', 'description': '体育相关的舆情信息'},
        {'name': '娱乐', 'description': '娱乐相关的舆情信息'}
    ]
    
    # 添加主题
    for topic_data in topics:
        topic = Topic(**topic_data)
        db.session.add(topic)
    
    db.session.commit()
    print(f"成功添加 {len(topics)} 个主题")

def init_monitor_rules():
    """
    初始化监控规则
    """
    print("初始化监控规则...")
    
    # 检查是否已有监控规则
    if MonitorRule.query.count() > 0:
        print("监控规则已存在，跳过初始化")
        return
    
    # 初始监控规则
    rules = [
        {
            'name': '政治热点监控',
            'keywords': '政策,改革,会议,领导人',
            'sources': '新闻网站,社交媒体',
            'is_active': True
        },
        {
            'name': '经济形势监控',
            'keywords': 'GDP,股市,房价,就业,通胀',
            'sources': '财经媒体,金融网站',
            'is_active': True
        },
        {
            'name': '社会民生监控',
            'keywords': '民生,社保,医疗,教育,环保',
            'sources': '综合媒体,社区论坛',
            'is_active': True
        }
    ]
    
    # 添加监控规则
    for rule_data in rules:
        rule = MonitorRule(**rule_data)
        db.session.add(rule)
    
    db.session.commit()
    print(f"成功添加 {len(rules)} 个监控规则")

def init_roles():
    """
    初始化角色
    """
    print("初始化角色数据...")
    
    # 检查是否已有角色数据
    if Role.query.count() > 0:
        print("角色数据已存在，跳过初始化")
        return
    
    # 初始角色
    roles = [
        {'name': '管理员', 'description': '系统管理员，拥有所有权限'},
        {'name': '普通用户', 'description': '普通用户，可以查看数据报表和最新报告'}
    ]
    
    # 添加角色
    for role_data in roles:
        role = Role(**role_data)
        db.session.add(role)
    
    db.session.commit()
    print(f"成功添加 {len(roles)} 个角色")

def init_users():
    """
    初始化用户
    """
    print("初始化用户数据...")
    
    # 检查是否已有用户数据
    if User.query.count() > 0:
        print("用户数据已存在，跳过初始化")
        return
    
    # 获取角色
    admin_role = Role.query.filter_by(name='管理员').first()
    user_role = Role.query.filter_by(name='普通用户').first()
    
    if not admin_role or not user_role:
        print("角色数据未找到，跳过用户初始化")
        return
    
    # 初始用户
    users = [
        {
            'username': 'admin',
            'real_name': '系统管理员',
            'email': 'admin@example.com',
            'phone': '13800138000',
            'role_id': admin_role.id,
            'password': 'admin123'  # 初始密码，后续应提示用户修改
        },
        {
            'username': 'user',
            'real_name': '测试用户',
            'email': 'user@example.com',
            'phone': '13900139000',
            'role_id': user_role.id,
            'password': 'user123'  # 初始密码
        }
    ]
    
    # 添加用户
    for user_data in users:
        password = user_data.pop('password')  # 提取密码
        user = User(**user_data)
        user.set_password(password)
        db.session.add(user)
    
    db.session.commit()
    print(f"成功添加 {len(users)} 个用户")
    print("初始管理员账号: admin / admin123")
    print("初始普通用户账号: user / user123")

def init_system_settings():
    """
    初始化系统设置
    """
    print("初始化系统设置...")
    
    # 检查是否已有系统设置
    if SystemSetting.query.count() > 0:
        print("系统设置已存在，跳过初始化")
        return
    
    # 创建系统设置
    setting = SystemSetting(
        app_name='政企智能舆情分析报告生成智能体应用系统',
        description='基于人工智能技术的政企舆情分析与报告生成系统'
    )
    
    db.session.add(setting)
    db.session.commit()
    print("系统设置初始化完成")

if __name__ == '__main__':
    try:
        init_database()
    except Exception as e:
        print(f"数据库初始化失败: {str(e)}")
        sys.exit(1)