"""
API接口模块
"""
from flask import Blueprint, jsonify, request
from .models import db, NewsArticle, SentimentAnalysis, Topic, Keyword
from datetime import datetime, timedelta

# 创建API蓝图
api = Blueprint('api', __name__)

@api.route('/articles', methods=['GET'])
def get_articles():
    """
    获取文章列表
    支持筛选参数：page, per_page, source, start_date, end_date
    """
    # 获取查询参数
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    source = request.args.get('source')
    start_date = request.args.get('start_date')
    end_date = request.args.get('end_date')
    
    # 构建查询
    query = NewsArticle.query
    
    if source:
        query = query.filter(NewsArticle.source == source)
    
    if start_date:
        start_datetime = datetime.strptime(start_date, '%Y-%m-%d')
        query = query.filter(NewsArticle.publish_time >= start_datetime)
    
    if end_date:
        end_datetime = datetime.strptime(end_date, '%Y-%m-%d') + timedelta(days=1)
        query = query.filter(NewsArticle.publish_time < end_datetime)
    
    # 分页查询
    pagination = query.order_by(NewsArticle.publish_time.desc()).paginate(
        page=page, per_page=per_page, error_out=False
    )
    
    # 构造响应数据
    articles = []
    for article in pagination.items:
        articles.append({
            'id': article.id,
            'title': article.title,
            'source': article.source,
            'url': article.url,
            'publish_time': article.publish_time.isoformat() if article.publish_time else None,
            'sentiment': article.sentiment.label if article.sentiment else None,
            'topics': [topic.name for topic in article.topics]
        })
    
    return jsonify({
        'items': articles,
        'total': pagination.total,
        'pages': pagination.pages,
        'page': page,
        'per_page': per_page
    })

@api.route('/articles/<int:article_id>', methods=['GET'])
def get_article(article_id):
    """
    获取单个文章详情
    """
    article = NewsArticle.query.get_or_404(article_id)
    
    return jsonify({
        'id': article.id,
        'title': article.title,
        'content': article.content,
        'source': article.source,
        'url': article.url,
        'publish_time': article.publish_time.isoformat() if article.publish_time else None,
        'crawl_time': article.crawl_time.isoformat(),
        'sentiment': {
            'score': article.sentiment.score,
            'label': article.sentiment.label,
            'confidence': article.sentiment.confidence
        } if article.sentiment else None,
        'topics': [{
            'name': topic.name,
            'description': topic.description
        } for topic in article.topics]
    })

@api.route('/statistics/sentiment', methods=['GET'])
def get_sentiment_statistics():
    """
    获取情感分析统计数据
    """
    # 按情感标签分组统计
    result = db.session.query(
        SentimentAnalysis.label,
        db.func.count(SentimentAnalysis.id)
    ).group_by(SentimentAnalysis.label).all()
    
    # 转换为字典格式
    statistics = {label: count for label, count in result}
    
    return jsonify(statistics)

@api.route('/keywords/trending', methods=['GET'])
def get_trending_keywords():
    """
    获取热门关键词
    """
    # 获取出现频率最高的20个关键词
    keywords = Keyword.query.order_by(Keyword.frequency.desc()).limit(20).all()
    
    return jsonify([{
        'word': keyword.word,
        'frequency': keyword.frequency
    } for keyword in keywords])

@api.route('/health', methods=['GET'])
def health_check():
    """
    健康检查接口
    """
    return jsonify({
        'status': 'ok',
        'timestamp': datetime.utcnow().isoformat()
    })