from django.shortcuts import render,redirect
import json
from user.models import User
from utils.error import errorMsg

def login(request):
    if request.method == 'GET':
        return render(request,'login.html')     
    else:
        uname = request.POST.get('username')
        pwd = request.POST.get('password')
        try:
            user = User.objects.get(username=uname,password=pwd)
            request.session['username'] = user.username
            return redirect('home')
        except:
            return errorMsg(request,'用户名或密码错误')
    
def registry(request):
    if request.method == 'GET':
        return render(request,'registry.html')
    else:
        uname = request.POST.get('username')
        pwd = request.POST.get('password')
        checkPWD = request.POST.get('checkPassword')
        try:
            User.objects.get(username=uname)
            # return render(request,'registry.html',{'error':'用户名已存在'})
        except:
            if not uname or not pwd or not checkPWD:
                return errorMsg(request,'请输入完整信息')
            if pwd != checkPWD:
                return errorMsg(request,'两次密码不一致')
            newUser = User.objects.create(username=uname,password=pwd)
            return redirect('/login')
        return errorMsg(request,'用户名已被注册')
    
def logOut(request):
    request.session.clear()
    return redirect('/login')