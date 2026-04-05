from django.db import models
from music.models import Song
# Create your models here.

class User(models.Model):
    id = models.AutoField('id',primary_key=True)
    username = models.CharField('用户名',max_length=255,default='')
    password = models.CharField('密码',max_length=255,default='')
    address = models.CharField('地址',max_length=255,default='北京')
    age = models.CharField('年龄',max_length=255,default='')
    sex = models.CharField('性别',max_length=255,default='')
    avatar = models.FileField('头像',upload_to='avatar',default='avatar/default.png')
    textarea = models.CharField('个人简介',max_length=255,default='这个人很懒，什么都没有留下')
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '用户数据'
        verbose_name_plural = verbose_name

class CollectSong(models.Model):
    id = models.AutoField('id',primary_key=True)
    song = models.ForeignKey(Song,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '收藏管理'
        verbose_name_plural = verbose_name

class RateSong(models.Model):
    id = models.AutoField('id',primary_key=True)
    song = models.ForeignKey(Song,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    rate = models.CharField('评分',max_length=255,default='')
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '评分管理'
        verbose_name_plural = verbose_name

class CommentSong(models.Model):
    id = models.AutoField('id',primary_key=True)
    song = models.ForeignKey(Song,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    content = models.CharField('评论内容',max_length=255,default='')
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '评论管理'
        verbose_name_plural = verbose_name

class HistorySong(models.Model):
    id = models.AutoField('id',primary_key=True)
    song = models.ForeignKey(Song,on_delete=models.CASCADE)
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    createTime = models.DateTimeField('创建时间',auto_now_add=True)

    class Meta:
        verbose_name = '播放记录'
        verbose_name_plural = verbose_name