from django.shortcuts import render, redirect
from user.models import User, CollectSong, RateSong
from music.models import Song
from django.http import HttpResponseNotFound

def addCollect(request, id):
    username = request.session.get('username')
    if not username:
        return redirect('login')
    try:
        userInfo = User.objects.get(username=username)
    except User.DoesNotExist:
        return HttpResponseNotFound("User not found")

    # 已收藏则不重复创建
    if not CollectSong.objects.filter(user=userInfo, song_id=int(id)).exists():
        CollectSong.objects.create(user=userInfo, song_id=int(id))
    return redirect(request.META.get('HTTP_REFERER', '/'))

def cancelCollect(request, id):
    username = request.session.get('username')
    if not username:
        return redirect('login')
    try:
        userInfo = User.objects.get(username=username)
    except User.DoesNotExist:
        return HttpResponseNotFound("User not found")
    CollectSong.objects.filter(user=userInfo, song_id=int(id)).delete()
    return redirect(request.META.get('HTTP_REFERER', '/'))

def addRate(request):
    username = request.session.get('username')
    if not username:
        return redirect('login')
    try:
        userInfo = User.objects.get(username=username)
    except User.DoesNotExist:
        return HttpResponseNotFound("User not found")

    if request.method == 'POST':
        songId = request.POST.get('songId')
        rateValue = request.POST.get('rateValue')

        try:
            songInfo = Song.objects.get(songId=songId)
        except Song.DoesNotExist:
            return HttpResponseNotFound("Song not found")

        existing = RateSong.objects.filter(user=userInfo, song=songInfo)
        if existing.exists():
            # 修复：允许更新已有评分
            existing.update(rate=rateValue)
        else:
            RateSong.objects.create(user=userInfo, song=songInfo, rate=rateValue)
        return redirect('home')
    else:
        songId = request.GET.get('songId')
        try:
            songInfo = Song.objects.get(songId=int(songId))
        except (Song.DoesNotExist, ValueError, TypeError):
            return HttpResponseNotFound("Song not found or invalid song ID")

        # 查询用户已有评分，方便页面回显
        existing_rate = RateSong.objects.filter(user=userInfo, song=songInfo).first()
        return render(request, 'addRate.html', {
            'userInfo': userInfo,
            'songInfo': songInfo,
            'existingRate': existing_rate.rate if existing_rate else None,
        })

def profile(request):
    username = request.session.get('username')
    if not username:
        return redirect('login')
    try:
        userInfo = User.objects.get(username=username)
    except User.DoesNotExist:
        return redirect('login')

    if request.method == 'POST':
        userInfo.address = request.POST.get('address', userInfo.address)
        userInfo.age = request.POST.get('age', userInfo.age)
        userInfo.sex = request.POST.get('sex', userInfo.sex)
        userInfo.textarea = request.POST.get('textarea', userInfo.textarea)
        if request.FILES.get('avatar'):
            userInfo.avatar = request.FILES['avatar']
        userInfo.save()
        return redirect('profile')

    collectList = CollectSong.objects.filter(user=userInfo).order_by('-createTime')
    rateList = RateSong.objects.filter(user=userInfo).order_by('-createTime')
    return render(request, 'profile.html', {
        'userInfo': userInfo,
        'collectList': collectList,
        'rateList': rateList,
    })
