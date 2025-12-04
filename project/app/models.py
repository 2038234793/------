"""
数据库模型定义
"""
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

# 创建数据库实例
db = SQLAlchemy()

class NewsArticle(db.Model):
    """
    新闻文章模型
    """
    __tablename__ = 'news_articles'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(500), nullable=False)
    content = db.Column(db.Text, nullable=False)
    source = db.Column(db.String(200))  # 新闻来源
    url = db.Column(db.String(1000))  # 原文链接
    publish_time = db.Column(db.DateTime)
    crawl_time = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关联
    sentiment_id = db.Column(db.Integer, db.ForeignKey('sentiment_analyses.id'))
    topics = db.relationship('Topic', secondary='article_topics', backref='articles')

class SentimentAnalysis(db.Model):
    """
    情感分析结果模型
    """
    __tablename__ = 'sentiment_analyses'
    
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Float)  # 情感得分
    label = db.Column(db.String(50))  # 情感标签（积极、中性、消极）
    confidence = db.Column(db.Float)  # 置信度
    analysis_time = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关联
    article = db.relationship('NewsArticle', backref='sentiment')

class Topic(db.Model):
    """
    主题模型
    """
    __tablename__ = 'topics'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), unique=True, nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class ArticleTopic(db.Model):
    """
    文章与主题的关联表
    """
    __tablename__ = 'article_topics'
    
    article_id = db.Column(db.Integer, db.ForeignKey('news_articles.id'), primary_key=True)
    topic_id = db.Column(db.Integer, db.ForeignKey('topics.id'), primary_key=True)
    relevance = db.Column(db.Float)  # 相关性得分
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Keyword(db.Model):
    """
    关键词模型
    """
    __tablename__ = 'keywords'
    
    id = db.Column(db.Integer, primary_key=True)
    word = db.Column(db.String(100), unique=True, nullable=False)
    frequency = db.Column(db.Integer, default=0)  # 出现频率
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class MonitorRule(db.Model):
    """
    监控规则模型
    """
    __tablename__ = 'monitor_rules'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    keywords = db.Column(db.Text)  # 关键词列表，以逗号分隔
    sources = db.Column(db.Text)  # 监控来源，以逗号分隔
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class Role(db.Model):
    """
    角色模型
    """
    __tablename__ = 'roles'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), unique=True, nullable=False)
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # 关联
    users = db.relationship('User', backref='role', lazy='dynamic')

class User(UserMixin, db.Model):
    """
    用户模型
    """
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(200), unique=True)
    real_name = db.Column(db.String(100))
    phone = db.Column(db.String(20))
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 外键
    role_id = db.Column(db.Integer, db.ForeignKey('roles.id'), nullable=False)
    
    def set_password(self, password):
        """
        设置密码（加密存储）
        """
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """
        验证密码
        """
        return check_password_hash(self.password_hash, password)
    
    def get_id(self):
        """
        获取用户ID，用于Flask-Login
        """
        return str(self.id)
    
    def update_login_info(self):
        """
        更新登录信息
        """
        self.updated_at = datetime.utcnow()

class SystemSetting(db.Model):
    """
    系统设置模型
    """
    __tablename__ = 'system_settings'
    
    id = db.Column(db.Integer, primary_key=True)
    app_name = db.Column(db.String(200), default='政企智能舆情分析报告生成智能体应用系统')
    logo_url = db.Column(db.String(500))
    description = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)