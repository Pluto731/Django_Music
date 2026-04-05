import json
from user.models import User
from music.models import Song,SongSheet,SongType

def getSongTypeList(type="全部分类"):
    if type == "全部分类":
        all_data = SongType.objects.all()
    else:
        all_data = SongType.objects.get(SongTypeId=type)
    return all_data

def getDefaultRecomment():
    return list(Song.objects.all()[:8])

def getHotSongSheetData():
    all_data = SongSheet.objects.all()
    return all_data[::-1]

def getTopData10():
    # 直接用 ORM 按发布时间降序取前10，避免全表加载
    return list(Song.objects.order_by('-createTime')[:10])

def seconds_miniutes(seconds):
    minutes, seconds = divmod(seconds, 60)
    return f'{int(minutes)}分{int(seconds)}秒'

def getSongBysheet(sheetId):
    # 问题在于SongSheet的歌单描述不对应
    all_data = Song.objects.filter(song_Sheet=int(sheetId))
    def map_fn(item):
        try:
            item.duration = seconds_miniutes(int(item.duration))
        except ValueError:
            item.duration = '未知'
        return item  # 必须 return item 才能 map 成功

    all_data = list(map(map_fn, all_data))
    return all_data
