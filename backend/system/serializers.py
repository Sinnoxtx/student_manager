# system/serializers.py
from rest_framework import serializers
from .models import User, Classes, Student

# 用户序列化
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

# 班级序列化
class ClassesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Classes
        fields = '__all__'

# 学生序列化
class StudentSerializer(serializers.ModelSerializer):
    class_name = serializers.ReadOnlyField(source='clazz.class_name')
    class Meta:
        model = Student
        fields = '__all__'