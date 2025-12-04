"""
网页视图模块
"""
from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.auth import check_permission
from .models import NewsArticle, SentimentAnalysis, Topic
from datetime import datetime, timedelta

# 创建主蓝图
views = Blueprint('views', __name__)

@views.route('/')
@login_required
def index():
    """
    首页
    显示舆情概览、最新文章、热点分析等
    """
    # 获取最新文章（10条）
    latest_articles = NewsArticle.query.order_by(NewsArticle.publish_time.desc()).limit(10).all()
    
    # 获取今日文章统计
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    today_count = NewsArticle.query.filter(NewsArticle.publish_time >= today).count()
    
    # 获取昨日文章统计
    yesterday = today - timedelta(days=1)
    yesterday_count = NewsArticle.query.filter(
        NewsArticle.publish_time >= yesterday,
        NewsArticle.publish_time < today
    ).count()
    
    # 计算增长率
    growth_rate = 0
    if yesterday_count > 0:
        growth_rate = ((today_count - yesterday_count) / yesterday_count) * 100
    
    # 获取热点主题
    hot_topics = Topic.query.join(NewsArticle.topics).group_by(Topic.id).limit(8).all()
    
    return render_template('index.html',
                          latest_articles=latest_articles,
                          today_count=today_count,
                          yesterday_count=yesterday_count,
                          growth_rate=growth_rate,
                          hot_topics=hot_topics,
                          current_user=current_user)

@views.route('/dashboard')
@login_required
def dashboard():
    """
    数据仪表盘
    显示各种统计图表和关键指标
    """
    # 获取最近7天的文章数量趋势
    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    
    # 这里简化处理，实际项目中可能需要更复杂的日期分组查询
    # 可以使用 SQLAlchemy 的 group_by 和 func.date 来实现
    
    # 获取情感分布数据
    sentiment_counts = {}
    for label in ['积极', '中性', '消极']:
        count = SentimentAnalysis.query.filter_by(label=label).count()
        sentiment_counts[label] = count
    
    return render_template('dashboard.html',
                          sentiment_counts=sentiment_counts,
                          current_user=current_user)

@views.route('/articles')
@login_required
def articles():
    """
    文章列表页
    """
    # 获取分页参数
    page = request.args.get('page', 1, type=int)
    per_page = 20
    
    # 分页查询
    pagination = NewsArticle.query.order_by(NewsArticle.publish_time.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    return render_template('articles.html', pagination=pagination, current_user=current_user)

@views.route('/article/<int:article_id>')
@login_required
def article_detail(article_id):
    """
    文章详情页
    """
    article = NewsArticle.query.get_or_404(article_id)
    
    return render_template('article_detail.html', article=article, current_user=current_user)

@views.route('/about')
def about():
    """
    关于页面
    """
    return render_template('about.html')

@views.errorhandler(404)
def page_not_found(e):
    """
    404页面
    """
    return render_template('404.html'), 404