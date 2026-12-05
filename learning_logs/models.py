from django.db import models
from django.contrib.auth.models import User
# 加入模型 User，再在 Topic 模型中加入 owner 字段，从而建立到模型 User 的外键关系

# Create your models here.
# 要了解可在模型中使⽤的各种字段,参考
# Django Model Field Reference
# （Django 模型字段参考）
class Topic(models.Model):
    # Model是定义了模型基本功能的类
    """用户学习的主题"""
    text = models.CharField(max_length=200)
    # CharField 是 由字符组成的数据，即文本
    # 参数 max_length 告诉 Django 要在数据库中预留多少空间，这里是 200 个字符的空间
    date_added = models.DateTimeField(auto_now_add=True)
    # 记录日期和时间的数据
    # 参数 auto_now_add = True 表示每当用户创建新主题时，Django 都会将这个属性自动设置成当前的日期和时间
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        """返回模型的字符串表示"""
        return self.text
        # 这个函数告诉 Django 如何表示模型的实例
        # 只要有这个函数，那每当需要生成表示模型实例的输出时，
        # Django 都会调用这个方法

class Entry(models.Model):
    """学到的有关某个主题的具体知识"""
    topic = models.ForeignKey(Topic, on_delete=models.CASCADE)
    """
    第⼀个属性topic 是个 ForeignKey 实例。
    外键（foreign key）是⼀个数据库术语，
    它指向数据库中的另⼀条记录，这⾥则是将每个条⽬关联到特
    定的主题。在创建每个主题时，都为其分配⼀个键（ID）。
    当需要在两项数据之间建⽴联系时，
    Django 就会使⽤与每项信息相关联的键。
    我们稍后将根据这些联系获取与特定主题相关联的所有条⽬。
    实参on_delete=models.CASCADE 让 Django 
    在删除主题的同时删除所有与之相关联的条⽬，这称为级联删除（cascading delete）。
    """
    text = models.TextField()
    # 它是⼀个 TextField 实例。这种字段的⻓度不受限制，因为我们不想限制条⽬的⻓度。
    date_added = models.DateTimeField(auto_now_add=True)
    # 这个属性让我们能够按创建顺序呈现条⽬，并在每个条⽬旁边放置时间戳

    class Meta:
        verbose_name_plural = 'entries'
        # 嵌套这个类，目的是存储用于管理模型的额外信息，
        # 包含的这个属性让 Django 在需要时使用 Entries 表示
        # 多个条目，否则 Django 就会用 Entrys 来表示多个条目
        # 因为默认是类名加 s
        # Meta 是 Metadata ，元数据的意思，就是存放模型全局配置的数据
        # 用来控制模型怎么工作，怎么显示，怎么排序的

    def __str__(self):
        # 这个方法告诉 Django 呈现条目时显示什么信息
        # 显示的是条目前 50 个字符，加上省略号
        # 这是给超过 50 个字符的条目考虑的
        # 如果是小于 50 个字符的条目还加上省略号是不是不妥呀 ？
        if len(self.text) > 50:
            return f"{self.text[:50]}..."
        else:
            return self.text
