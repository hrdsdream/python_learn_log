from django import forms

from .models import Topic,Entry

class TopicForm(forms.ModelForm):
    class Meta:
        model = Topic
        # 根据 Topic 创建表单
        fields = ['text']
        # 只包含‘text’字段
        labels = {'text':''}
        # 空字符表示不要为这个字段创建标签
# 总结：
# 这个 ModelForm 只包含 Meta 类，
# 这个包含的类告诉 Django 根据哪个模型
# 创建表单以及在表单中包含哪些字段。

class EntryForm(forms.ModelForm):
    class Meta:
        model = Entry
        fields = ['text']
        labels = {'text':''}
        widgets = {'text': forms.Textarea(attrs={'cols': 80})}
        # 通过设置属性 widgets，可覆盖 Django 选择的默认⼩部件
        # 这⾥让 Django 使⽤宽度为 80 列（⽽不是默认的 40 列）的
        # forms.Textarea 元素。
        # 这给⽤户编写有意义的条⽬提供了⾜够的空间。
