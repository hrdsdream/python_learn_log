from django.contrib import admin

# Register your models here.

from .models import Topic,Entry
# 上面的句号让 Django 在 admin.py 所在的目录下寻找 models.py 模块
# 然后从中导入我们创建的模型

admin.site.register(Topic)
admin.site.register(Entry)
# 让  Django  通过管理网站管理模型


