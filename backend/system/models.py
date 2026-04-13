# system/models.py
from django.db import models

# 用户模型
class User(models.Model):
    username = models.CharField(max_length=50, unique=True, verbose_name="用户名")
    password = models.CharField(max_length=50, verbose_name="密码")

    class Meta:
        db_table = 'user'
        verbose_name = "用户"

# 班级模型
class Classes(models.Model):
    class_name = models.CharField(max_length=100, verbose_name="班级名称")

    class Meta:
        db_table = 'classes'
        verbose_name = "班级"

# 学生模型
class Student(models.Model):
    name = models.CharField(max_length=50, verbose_name="姓名")
    age = models.IntegerField(null=True, verbose_name="年龄")
    gender = models.CharField(max_length=10, null=True, verbose_name="性别")
    clazz = models.ForeignKey(Classes, on_delete=models.CASCADE, db_column='class_id', verbose_name="班级")

    class Meta:
        db_table = 'student'
        verbose_name = "学生"