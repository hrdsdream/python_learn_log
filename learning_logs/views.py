from django.shortcuts import render, redirect
# render 函数根据视图提供的数据渲染响应
# 导⼊了 redirect 函数，⽤户提交主题
# 后将使⽤这个函数重定向到⽹⻚topics

from django.contrib.auth.decorators import login_required
# 引入这个函数，用于 装饰器，验证登录状态

from django.http import Http404


from .models import Topic, Entry
from .forms import TopicForm, EntryForm

def check_topic_owner(topic,request):
    if topic.owner != request.user:
        raise Http404
    # 获取数据后检查这些是否为当前用户，为什么不直接像 Topics
    # 视图函数中一样，直接取对应用户的数据？


# Create your views here.
def index(request):
    """学习笔记主页"""
    return render(request, 'learning_logs/index.html')
    # 第二个参数是可用于创建网页的模版

@login_required
# login_required() 的代码检查⽤户是否已登录。仅当⽤户已登录时，
# Django 才运⾏ topics() 的代码。如果⽤户未登录，就重定向到登录⻚⾯
def topics(request):
    "显示所有主题"
    topics = Topic.objects.filter(owner=request.user).order_by('date_added')
    # Django 从服务器那里收到的 request
    # 对象。我们查询数据库：请求提供
    # Topic 对象，并根据属性 date_added
    # 进行排序。返回的查询集被赋给
    # topics。
    # .filter(owner=request.user)是后面加上的，意思是
    # 只取出 owner 为当前请求用户的数据，从而让每个用户只能访问自己
    # 的主题和对应的条目数据

    context = {'topics':topics}
    # 定义⼀个将发送给模板的上下⽂。
    # 上下⽂（context）是⼀个字典，
    # 其中的键是将⽤来在模板中访问数据的名称，
    # ⽽值是要发送给模板的数据

    return render(request, 'learning_logs/topics.html', context)
    # 在创建使⽤数据的⽹⻚时，调⽤了
    # render()，并向它传递对象 request、
    # 要使⽤的模板和字典context

@login_required
def topic(request, topic_id):
    "显示单个主题及其所有的条目"
    topic = Topic.objects.get(id=topic_id)
    # 确认请求的主题属于当前用户
    check_topic_owner(topic, request)

    entries = topic.entry_set.order_by('-date_added')
    # date_added 前⾯的减号指定按降序排列，
    # 即先显⽰最近的条⽬。

    # 上面两句代码称为 查询
    # 实际开发中，可以现在shell中尝试代码是
    # 否能够运行，这样可以减少在创建网页时的
    # 纠错成本

    context = {'topic':topic,'entries':entries}
    return render(request, 'learning_logs/topic.html', context)

@login_required
def new_topic(request):
    """添加新主题"""
    if request.method != 'POST':
        # 未提交数据(除了 GET 和 POST 之外还有别的请求方法)：
        # 创建一个新表单（不提供任何实参就可以）
        form = TopicForm()
    else:
        # POST 提交的数据：对数据进行处理
        form = TopicForm(data=request.POST)
        if form.is_valid():  # 核实用户填写了必不可少的字段
            # form.save()  # 用户提交的信息是有效的，所以存入数据库
            new_topic = form.save(commit=False)
            new_topic.owner = request.user
            new_topic.save()
            # 上面三句代码是为了给这个新的 主题 加上 owner 的值
            # 因为表单中没有指定 owner 的值，如果就直接保存到数据
            # 库会报错，因为这时这个实例是不完整的，
            # commit=False 这个参数就是不提交，然后这个函数就会
            # 返回一个 Topic 的实例，这样我们就能手动加上 owner
            # 的值了
            return redirect('learning_logs:topics')
            # 冒号前面是应用命名空间：
            # 来源：
            # 这个名称是在应用的 urls.py 文件定义的 app_name
            # 作用：
            # 用于指定后面给的 URL 是属于哪个应用程序的，
            # 即使不同应用程序出现重名的 URL ，依然能准确重定向

            # topics是 URL 模式的名称，
            # 同样在应用的 urls.py 文件中，定义 URL 模式时给出

            # 总结：
            # 保存数据后就可以回到主题页面，
            # 就能看见我们添加的主题已经显示在页面上了

    # 显示空表单或指出表单数据无效
    context = {'form': form}
    return render(request, 'learning_logs/new_topic.html', context)

@login_required
def new_entry(request, topic_id):
    """在特定主题中添加新条目"""
    topic = Topic.objects.get(id=topic_id)
    check_topic_owner(topic,request)

    if request.method != 'POST':
        # 为提交数据，创建一个空表单
        form = EntryForm()
    else:
        # 提交了数据，要对数据进行处理
        form = EntryForm(data=request.POST)
        if form.is_valid():
            new_entry = form.save(commit=False)
            # 让 Django 创建⼀个新的条⽬对象，
            # 并将其赋给new_entry，但不保存到数据库中
            new_entry.topic = topic
            new_entry.save()
            return redirect('learning_logs:topic', topic_id=topic_id)

    # 显示空表单或指定表单数据无效
    context = {'topic': topic, 'form': form}
    return render(request, 'learning_logs/new_entry.html', context)

@login_required
def edit_entry(request, entry_id):
    """编辑既有条目"""
    entry = Entry.objects.get(id=entry_id)
    topic = entry.topic
    # entry 是一个类实例
    check_topic_owner(topic,request)

    if request.method != 'POST':
        # 初次请求：使用当前的条目填充表单
        form = EntryForm(instance=entry)
    else:
        # 提交了数据
        form = EntryForm(instance=entry, data=request.POST)
        if form.is_valid():
            form.save()
            return redirect('learning_logs:topic', topic_id=topic.id)
    context = {'entry': entry, 'topic': topic, 'form': form}
    return render(request, 'learning_logs/edit_entry.html', context)


