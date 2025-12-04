"""
舆情数据爬虫工具示例
用于演示如何从网络获取舆情数据
"""
import requests
from bs4 import BeautifulSoup
import time
import json
from datetime import datetime
import logging

# 配置日志
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    filename='logs/spider.log',
    filemode='a'
)
logger = logging.getLogger('yuqing_spider')

class NewsSpider:
    """
    简单的新闻爬虫类
    用于从指定网站抓取新闻文章
    """
    
    def __init__(self, headers=None, delay=2):
        """
        初始化爬虫
        
        Args:
            headers: 请求头字典
            delay: 爬取间隔时间（秒）
        """
        self.headers = headers or {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        self.delay = delay
        self.session = requests.Session()
        self.session.headers.update(self.headers)
    
    def fetch_page(self, url):
        """
        获取页面内容
        
        Args:
            url: 页面URL
            
        Returns:
            BeautifulSoup对象
        """
        try:
            response = self.session.get(url, timeout=10)
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            return BeautifulSoup(response.text, 'html.parser')
        except Exception as e:
            logger.error(f"获取页面失败 {url}: {str(e)}")
            return None
    
    def crawl_example_news(self, base_url, page_count=1):
        """
        示例：爬取某新闻网站
        注意：实际使用时需要根据目标网站的HTML结构进行修改
        
        Args:
            base_url: 基础URL
            page_count: 要爬取的页数
            
        Returns:
            新闻文章列表
        """
        articles = []
        
        for page in range(1, page_count + 1):
            logger.info(f"开始爬取第 {page} 页")
            
            # 构造分页URL（需要根据实际网站修改）
            page_url = f"{base_url}?page={page}"
            
            # 获取页面
            soup = self.fetch_page(page_url)
            if not soup:
                continue
            
            # 提取文章列表（需要根据实际网站HTML结构修改）
            # 这里只是示例，实际使用时需要分析目标网站的HTML结构
            try:
                # 假设文章列表在class为'news-list'的div中
                news_list = soup.select('.news-list .news-item')
                
                for item in news_list:
                    # 提取文章信息
                    title_elem = item.select_one('.title a')
                    if not title_elem:
                        continue
                    
                    title = title_elem.get_text().strip()
                    article_url = title_elem.get('href')
                    
                    # 确保URL是完整的
                    if not article_url.startswith(('http://', 'https://')):
                        article_url = base_url.rstrip('/') + '/' + article_url.lstrip('/')
                    
                    # 提取发布时间（示例）
                    time_elem = item.select_one('.time')
                    publish_time = time_elem.get_text().strip() if time_elem else None
                    
                    # 提取摘要（示例）
                    summary_elem = item.select_one('.summary')
                    summary = summary_elem.get_text().strip() if summary_elem else ''
                    
                    # 获取文章详情
                    article = self.get_article_detail(article_url)
                    
                    if article:
                        # 合并信息
                        article['title'] = title
                        article['url'] = article_url
                        article['source'] = base_url.split('/')[2]  # 从URL提取域名作为来源
                        if publish_time and not article.get('publish_time'):
                            article['publish_time'] = publish_time
                        
                        articles.append(article)
                        logger.info(f"成功爬取文章: {title}")
                    
                    # 控制爬取频率
                    time.sleep(self.delay)
                    
            except Exception as e:
                logger.error(f"解析页面失败 {page_url}: {str(e)}")
                continue
        
        return articles
    
    def get_article_detail(self, url):
        """
        获取文章详情
        注意：需要根据目标网站的HTML结构进行修改
        
        Args:
            url: 文章URL
            
        Returns:
            文章详情字典
        """
        try:
            soup = self.fetch_page(url)
            if not soup:
                return None
            
            # 提取文章内容（需要根据实际网站HTML结构修改）
            # 这里只是示例
            content_elem = soup.select_one('.article-content, .content, #content')
            if not content_elem:
                logger.warning(f"无法提取文章内容: {url}")
                return None
            
            content = content_elem.get_text().strip()
            
            # 尝试提取发布时间（需要根据实际网站HTML结构修改）
            publish_time = None
            time_elem = soup.select_one('.publish-time, .time, .article-time')
            if time_elem:
                publish_time = time_elem.get_text().strip()
            
            # 提取作者（示例）
            author = None
            author_elem = soup.select_one('.author, .byline')
            if author_elem:
                author = author_elem.get_text().strip()
            
            return {
                'content': content,
                'publish_time': publish_time,
                'author': author,
                'crawl_time': datetime.now().isoformat()
            }
            
        except Exception as e:
            logger.error(f"获取文章详情失败 {url}: {str(e)}")
            return None
    
    def save_articles(self, articles, filename='articles.json'):
        """
        保存文章到JSON文件
        
        Args:
            articles: 文章列表
            filename: 保存的文件名
        """
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(articles, f, ensure_ascii=False, indent=2)
            logger.info(f"成功保存 {len(articles)} 篇文章到 {filename}")
        except Exception as e:
            logger.error(f"保存文章失败: {str(e)}")

# 示例用法
if __name__ == '__main__':
    # 创建日志目录
    import os
    if not os.path.exists('logs'):
        os.makedirs('logs')
    
    # 初始化爬虫
    spider = NewsSpider(delay=3)  # 设置3秒延迟，避免过快爬取
    
    # 爬取示例网站（这里使用示例URL，请替换为实际要爬取的网站）
    # base_url = 'https://example.com/news'
    # articles = spider.crawl_example_news(base_url, page_count=2)
    
    # 由于是示例，这里不实际爬取，只输出提示
    print("舆情爬虫工具示例")
    print("使用方法:")
    print("1. 修改 NewsSpider 类中的选择器以适应目标网站")
    print("2. 设置正确的 base_url")
    print("3. 调用 crawl_example_news 方法开始爬取")
    print("\n注意: 请遵守网站的robots.txt规则，合理设置爬取频率")