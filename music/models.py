from django.db import models

# Create your models here.
from django.db import models

# Create your models here.
class SongType(models.Model):
    SongTypeId = models.AutoField('id',primary_key=True)
    title = models.CharField('歌单类型',max_length=255,default='',unique=True)
    desc = models.CharField('歌单描述',max_length=255,default='')
    tagList = models.CharField('标签列表',max_length=255,default='')
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '歌单类型'
        verbose_name_plural = verbose_name

class SongSheet(models.Model):
    sheetId = models.AutoField('歌单名',primary_key=True)
    title = models.CharField('歌单类型',max_length=255,default='',unique=True)
    img = models.CharField('图片',max_length=255,default='')
    musicNum = models.CharField('歌曲数量',max_length=255,default='')
    song_Type = models.ForeignKey(SongType,on_delete=models.CASCADE)
    createTime = models.DateTimeField('发布时间',max_length=255,default='')

    class Meta:
        verbose_name = '歌单管理'
        verbose_name_plural = verbose_name

class Song(models.Model):
    songId = models.AutoField('id',primary_key=True)
    song_Sheet = models.ForeignKey(SongSheet,on_delete=models.CASCADE)
    title = models.CharField('歌名',max_length=255,default='',unique=True)
    singer = models.CharField('歌手',max_length=255,default='')
    type = models.CharField('歌曲类型',max_length=255,default='')
    albumTitle = models.CharField('专辑名',max_length=255,default='')
    duration = models.CharField('歌曲时长',max_length=255,default='')
    lyric = models.CharField('歌词',max_length=255,default='')
    img = models.CharField('图片',max_length=255,default='')
    songUrl = models.FileField('歌曲链接',upload_to='music')
    createTime = models.DateTimeField('发布时间',max_length=255,default='')

    class Meta:
        verbose_name = '歌曲管理'
        verbose_name_plural = verbose_name