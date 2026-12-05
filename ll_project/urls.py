"""
URL configuration for ll_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("learning_logs.urls")),
    path('accounts/', include('accounts.urls')),
]
# 1.第二个 path 中的 "" 在这个路由配置文件中，
# 代表的含义是在当前文件的基准路径，
# 就是这个网站的根路径
# 假如在 learning_logs 的 urls.py
# 这个子路由配置文件中出现，
# 代表的就是这个应用程序被挂载的基准路径，
# 在这里的话和网站的根路径是一样额的，
# 因为挂载的时候是没有添加任何内容的

# 2.其实 admin.site.urls 也可以用
# include函数包裹起来，但是这样有点 verbose 了
# 加和不加是结果和过程基本都是一样的，
# 它就是一张路由表

# 3.include的意思是接下来的路由规则
# 不在这里给出而是到括号中给出的文件中去找，
# 这个文件就是 learning_logs 文件夹下的 urls.py 文件

# 4.为什么主路由中的 URL 模式都是没有命名的？
#   因为没有那个必要：主路由的任务是做 include 分发
#   具体与 视图函数 有关联的工作 都给 子路由 去实现
#   未来想要挂载应用也特别简单，只需要赋值应用程序文件夹
#   然后在 主路由 来一句 含 include 的 URL 模式就可以了
#   这体现了模块化、封装、分而治之的思想

# 5.不同于 admin.site.urls ，我们的
#   learning_logs.urls 是一个路由配置文件，
#   而其中的列表，名为urlpatterns，它就是我们说的路由表

# 6.当一个浏览器访问一个网址的时候，django 实际
#   上就是在查表，查找所以的路由配置文件的路由表
#   用 for 循环一个个匹配，匹配上了就去执行对应的视图

