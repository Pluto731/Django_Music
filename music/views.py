from django.shortcuts import render, redirect
import json
from user.models import User, CollectSong, HistorySong, RateSong, CommentSong
from music.models import Song, SongSheet, SongType
from utils import homeUtilsFn

# Create your views here.

def home(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    typeList = homeUtilsFn.getSongTypeList()

    # 尝试个性化推荐，失败则降级为默认推荐
    try:
        from utils.recommendationTensorflow import predict
        recommentList = predict(userInfo.id)
        if not recommentList:
            recommentList = homeUtilsFn.getDefaultRecomment()
    except Exception:
        recommentList = homeUtilsFn.getDefaultRecomment()

    hotSongSheetList = homeUtilsFn.getHotSongSheetData()[:8]
    topData10 = homeUtilsFn.getTopData10()
    for num, i in enumerate(topData10, 1):
        i.num = num
    return render(request, 'index.html', {
        'userInfo': userInfo,
        'typeList': typeList,
        'recommendList': recommentList,
        'hotSongSheetList': hotSongSheetList,
        'topData10': topData10
    })

def music(request, id):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    musicInfo = Song.objects.get(songId=id)

    # 修复 Bug：用 exists() 判断，避免 flag 被循环末尾覆盖
    if not HistorySong.objects.filter(user=userInfo, song_id=int(id)).exists():
        HistorySong.objects.create(user=userInfo, song_id=int(id))

    CommentList = CommentSong.objects.filter(song=musicInfo).order_by('-createTime')

    if request.method == 'POST':
        content = request.POST.get('content')
        if content:
            CommentSong.objects.create(user=userInfo, song=musicInfo, content=content)
            return redirect('music', id=id)

    return render(request, 'music.html', {
        'userInfo': userInfo,
        'musicInfo': musicInfo,
        'songId': id,
        'CommentList': CommentList
    })

def songSheetList(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    typeList = homeUtilsFn.getSongTypeList()
    defaultType = int(typeList[0].SongTypeId)
    if request.GET.get('defaultType'):defaultType = int(request.GET.get('defaultType'))
    typeId = homeUtilsFn.getSongTypeList(defaultType)
    songSheet = SongSheet.objects.filter(song_Type=typeId)[::-1]
    return render(request, 'songSheetList.html', {
        'userInfo': userInfo,
        'typeList': typeList,
        'defaultType': defaultType,
        'songSheetList': songSheet
    })

def songSheetDetail(request, id):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    songSheet = SongSheet.objects.get(sheetId=id)
    # 修复 Bug：操作实例属性 songSheet，而非类属性 SongSheet
    try:
        tagList = json.loads(songSheet.song_Type.tagList)
    except (json.JSONDecodeError, TypeError):
        tagList = []
    songList = homeUtilsFn.getSongBysheet(id)
    userCollectList = CollectSong.objects.filter(user=userInfo)
    collected_ids = {c.song.songId for c in userCollectList}
    for item in songList:
        item.status = item.songId in collected_ids
    return render(request, 'songSheetDetail.html', {
        'userInfo': userInfo,
        'songList': songList,
        'songSheet': songSheet,
        'userCollectList': userCollectList,
        'tagList': tagList
    })

def history(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    historyList = HistorySong.objects.filter(user=userInfo).order_by('-createTime')
    return render(request, 'history.html', {
        'userInfo': userInfo,
        'historyList': historyList,
    })

def search(request):
    username = request.session.get('username')
    userInfo = User.objects.get(username=username)
    if request.method == 'POST':
        searchWord = request.POST.get('searchWord')
        resultData = Song.objects.filter(title__icontains=searchWord)
        return render(request, 'search.html', {
            'userInfo': userInfo,
            'resultData': resultData,
        })
    else:
        return render(request, 'search.html', {
            'userInfo': userInfo,
        })