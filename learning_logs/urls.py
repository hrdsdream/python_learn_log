"""定义 learning_logs 的 URL 模式"""
from django.urls import path

from . import views
# 从当前文件所属的文件夹中导入模块 views

app_name = 'learning_logs'
# 使 django 能将 不同应用程序中的 urls.py 区分开
urlpatterns = [
    # 主页
    path("", views.index, name='index'),
    # 显示所有主题的页面
    # 新的 URL 模式为topics/
    path('topics/', views.topics, name='topics'),
    path('topics/<int:topic_id>/', views.topic, name='topic'),
    # 网址中与<int:topic_id>匹配的部分
    # 应该是一个整数，匹配后会赋值给topic_id
    path('new_topic/', views.new_topic, name='new_topic'),
    # 这个 url 模式会将请求交给视图函数 new_topic() 处理
    path('new_entry/<int:topic_id>/', views.new_entry, name='new_entry'),
    # <int:topic_id>是 Django 路由配置中的动态路径变量语法
    # 整体的作用：
    # 捕获网址中的一段内容，将其转换成特定的数据类型，
    # 然后作为一个参数传递给视图函数。
    # 每个部分的作用：
    # <>表示这是一个动态变量
    # int 要求捕获的 URL 的这部分必须是纯数字，才会被赋值给这个参数
    # topic_id 是这个动态变量的变量名
    path('edit_entre/<int:entry_id>/', views.edit_entry, name='edit_entry')
    # 用于编辑条目的页面，
    # 与形如http://localhost:8000/edit_entry/id/的 URL 匹配
]
# 这个列表变量包含了可在 learning_logs
# 应用程序中请求的网页

# URL 模式 就是调用 path 函数，
# 第一个参数是请求的 URL，Django 就是要将这个
# URL 给一个视图，并搜索所有 URL 模式，找到与之
# 匹配的（这其中不包括项目的基础 URL：http://localhost:8000/）

# 如果请求的URL 与任何既有的 URL 模式都不匹配，
# Django 将返回⼀个错误⻚⾯。

# 第二个参数指定要调用的视图函数
# 当请求的 URL 与前述正则表达式匹配时，
# Django 将调⽤ view.py 中 index 函数
