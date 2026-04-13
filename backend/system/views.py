# system/views.py
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User, Classes, Student
from .serializers import UserSerializer, ClassesSerializer, StudentSerializer

# 登录接口
class LoginView(APIView):
    def post(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        try:
            user = User.objects.get(username=username, password=password)
            return Response({"code": 200, "msg": "登录成功", "data": UserSerializer(user).data})
        except User.DoesNotExist:
            return Response({"code": 400, "msg": "用户名或密码错误"}, status=status.HTTP_400_BAD_REQUEST)

# 班级CRUD
class ClassesView(APIView):
    def get(self, request):
        data = Classes.objects.all()
        return Response({"code":200,"data":ClassesSerializer(data,many=True).data})
    def post(self, request):
        ser = ClassesSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,"msg":"添加成功"})
        return Response({"code":400,"msg":ser.errors})
    def put(self, request):
        obj = Classes.objects.get(id=request.data.get('id'))
        ser = ClassesSerializer(obj, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,"msg":"修改成功"})
        return Response({"code":400,"msg":ser.errors})
    def delete(self, request):
        Classes.objects.get(id=request.data.get('id')).delete()
        return Response({"code":200,"msg":"删除成功"})

# 学生CRUD
class StudentView(APIView):
    def get(self, request):
        data = Student.objects.all()
        return Response({"code":200,"data":StudentSerializer(data,many=True).data})
    def post(self, request):
        ser = StudentSerializer(data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,"msg":"添加成功"})
        return Response({"code":400,"msg":ser.errors})
    def put(self, request):
        obj = Student.objects.get(id=request.data.get('id'))
        ser = StudentSerializer(obj, data=request.data)
        if ser.is_valid():
            ser.save()
            return Response({"code":200,"msg":"修改成功"})
        return Response({"code":400,"msg":ser.errors})
    def delete(self, request):
        Student.objects.get(id=request.data.get('id')).delete()
        return Response({"code":200,"msg":"删除成功"})