from django.shortcuts import render

def errorMsg(request,errorMsg):
    return render(request,'error.html',{'errorMsg':errorMsg})