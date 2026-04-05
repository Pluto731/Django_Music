import csv
import time

from spiderPublic import PublicUtilsFn
import requests
import json
import os
import pandas as pd
import random
import sys
import django
sys.path.append('D:/Learning/Python Projext/django_project/个性化音乐推荐系统') 
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '个性化音乐推荐系统.settings')
django.setup()
from music.models import SongType, SongSheet, Song
from django.utils.timezone import make_aware
from datetime import datetime

def get_json(id):
    timestamp = publicObj.getTimeStamp()
    args = {
        "id": id,
        "appid": publicObj.appid,
        "timestamp": timestamp,
        "pageSize": 50
    }
    signParam = "appid={0}&id={1}&pageSize={2}&timestamp={3}{4}".format(publicObj.appid,args['id'],
                                                                           args['pageSize'],
                                                                           timestamp,publicObj.secert)
    args["sign"] = publicObj.md5Encode(signParam)
    res = requests.get(url=publicObj.songUrl, params=args)
    # print(res.json())
    return res.json()

def parse_json(response, SongSheetId):
    dataList = response['data']['trackList']
    for song in dataList:
        try:
            id = song['assetId']
            title = song['title']
            singer = song['artist'][0]['name']
            type = song['genre']
            albumTitle = song['albumTitle']
            duration = song['duration']
            lyric = song['lyric']
            img = song['pic']
            createTime = song['releaseDate'][:10]

            # 获取歌曲播放地址
            try:
                songUrl = publicObj.getMusicInfo(id)["data"]["path"]
            except:
                songUrl = ''

            # 下载成功才写入 CSV
            audio_path = ''
            if songUrl:
                randomFilename = str(random.randint(1, 1000000)) + '.mp3'
                try:
                    download_audio(songUrl, 'D:/Learning/Python Projext/django_project/个性化音乐推荐系统/media/music', randomFilename)
                    print(f"Downloaded audio file: {randomFilename}")
                    audio_path = 'music/' + randomFilename
                except Exception as e:
                    print(f"下载失败：{title}, 错误: {e}")
                    continue  # 不写入 CSV

            # 写入 CSV 的前提是 audio_path 成功
            if audio_path:
                resultData = [id, SongSheetId, title, singer, type, albumTitle, duration, lyric, img, audio_path, createTime]
                publicObj.save_to_songCSV(resultData)
                print(f"{title} - 歌曲爬取完毕")
            else:
                print(f"{title} - 没有音频路径，跳过")
        except Exception as e:
            print(f"处理歌曲失败: {e}")
            continue

def download_audio(url, local_folder, filename):
    if not os.path.exists(local_folder):
        os.makedirs(local_folder)
    local_path = os.path.join(local_folder, filename)

    response = requests.get(url)
    if response.status_code == 200:
        with open(local_path, 'wb') as file:
            file.write(response.content)
    else:
        raise Exception(f"下载失败，状态码：{response.status_code}")


def main(startSheet,endSheet):
    SongSheetList = []
    with open('./songSheet.csv', 'r', encoding='utf-8') as reader:
        readerCSV = csv.reader(reader)
        next(readerCSV)
        for songSheet in readerCSV:
            SongSheetList.append(songSheet)
    for songSheet in SongSheetList[startSheet:endSheet]:
        print('歌单名称为：'+songSheet[1])
        resJson = get_json(songSheet[0])
        parse_json(resJson,songSheet[0])

def clearData():
    df = pd.read_csv('./song.csv')
    print("总条数为%d" %df.shape[0])
    return df.values

def save_to_sql():
    data = clearData()
    allSheetList = SongSheet.objects.all()

    for song in data:
        try:
            song_url = song[9]
            # 过滤掉没有音频文件的项（比如为空或仅是 "music/"）
            if not song_url or song_url.strip() == "music/":
                continue

            for sheet in allSheetList:
                if song[1] == sheet.sheetId:
                    Song.objects.create(
                        song_Sheet=sheet,
                        title=song[2],
                        singer=song[3],
                        type=song[4],
                        albumTitle=song[5],
                        duration=song[6],
                        lyric=song[7],
                        img=song[8],
                        songUrl=song[9],
                        createTime=song[10]
                    )
        except Exception as e:
            print(f"插入失败: {e}")
            continue
    print('歌曲存入完毕')

if __name__ == '__main__':
    publicObj = PublicUtilsFn()
    # publicObj.init_song()
    # main(0,5)
    save_to_sql()