"""
舆情处理系统主应用包
"""

# 应用版本
__version__ = '1.0.0'

# 导出主要组件
from .core import create_app
from .models import db

__all__ = ['create_app', 'db']