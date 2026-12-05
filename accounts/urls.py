""" 为应用程序 accounts 定义 URL 模式"""
from django.urls import path, include

from . import views

app_name = 'accounts'

urlpatterns = [
    # 包含默认的身份验证 URL
    path('', include('django.contrib.auth.urls')),
    # 注册页面
    path('register/', views.register, name='register'),
]
# 注意这里的 django.contrib.auth.urls 是一个
# 路由配置文件，不是想主路由中第一个 URL 模式中的
# 那种路由表，所以必须使用 include 函数
# 其实无论是 路由表 还是 路由配置文件，直接写
# include 函数 就一定不会出错
