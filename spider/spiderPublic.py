import requests
import json
import time
import hashlib
import os
import csv

class PublicUtilsFn:
    def __init__(self):
        self.sheetUrl = 'https://music.91q.com/v1/tracklist/list'
        self.songUrl = 'https://music.91q.com/v1/tracklist/info'
        self.musicinfoUrl = 'https://music.91q.com/v1/song/tracklink'
        self.secert = '0b50b02fd0d73a9c4c8c3a781c30845f'
        self.appid = 16073360

    def init_songSheet(self):
        if not os.path.exists('./songSheet.csv'):
            with open('./songSheet.csv', 'w', encoding='utf-8', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow([
                    'id',
                    'title',
                    'desc',
                    'taglist',
                    'img',
                    'type',
                    'musicNum',
                    'createTime'
                ])

    def init_song(self):
        if not os.path.exists('./song.csv'):
            with open('./song.csv', 'w', encoding='utf-8', newline='') as csvfile:
                writer = csv.writer(csvfile)
                writer.writerow([
                    'assetid',
                    'songSheetid',
                    'title',
                    'singer',
                    'type',
                    'alumtitle',
                    'duration',
                    'lyric',
                    'img',
                    'songurl',
                    'createTime'
                ])

    def save_to_songSheetCSV(self, row):
        with open('./songSheet.csv', 'a', encoding='utf-8', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(row)

    def save_to_songCSV(self, row):
        with open('./song.csv', 'a', encoding='utf-8', newline='') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(row)

    def md5Encode(self, str):
        m = hashlib.md5()
        m.update(str.encode('utf-8'))
        return m.hexdigest()

    def getTimeStamp(self):
        return int(time.time())
    
    def getMusicInfo(self,TSID):
        timestamp = self.getTimeStamp()
        args = {
            "sign":"",
            "appid": self.appid,
            "TSID": TSID,
            "timestamp": timestamp
        }
        signParam = "TSID={0}&appid={1}&timestamp={2}{3}".format(TSID,self.appid,timestamp,self.secert)
        args["sign"] = self.md5Encode(signParam)
        res = requests.get(url=self.musicinfoUrl,params=args)
        return res.json()