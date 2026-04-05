from spiderPublic import PublicUtilsFn

import requests
import json
import django
import os
import pandas as pd 
import sys
sys.path.append('D:/Learning/Python Projext/django_project/个性化音乐推荐系统')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', '个性化音乐推荐系统.settings')
django.setup()
from music.models import SongType, SongSheet, Song

typeList = [{
    'subCateId':2368,
    'name':'华语',   
},{
    'subCateId':2369,
    'name':'欧美',   
},{
    'subCateId':2370,
    'name':'粤语',   
},{
    'subCateId':2371,
    'name':'日语',   
},{
    'subCateId':2372,
    'name':'韩语',   
},{
    'subCateId':2374,
    'name':'小语种',   
}
]

def get_json(type,page):
    timestamp = publicObj.getTimeStamp()
    args = {
        "sign": "",
        "appid": publicObj.appid,
        "subCateId": type['subCateId'],
        "pageNo": page,
        "timestamp": timestamp,
        "pagesize": '50'
    }
    signParam = "appid={0}&pageNo={1}&pagesize={2}&subCateId={3}&timestamp={4}{5}".format(publicObj.appid,
                                                                                          args['pageNo'],
                                                                                          args['pagesize'],
                                                                                          args['subCateId'],
                                                                                          timestamp,publicObj.secert)
    args['sign'] = publicObj.md5Encode(signParam)
    res = requests.get(url=publicObj.sheetUrl, params=args)
    print(res.json())
    return res.json()

def parse_json(response,type):
    dataList = response['data']['result']
    for sheet in dataList:
        id = sheet['id']
        title = sheet['title']
        desc = sheet['desc']
        tagList = json.dumps(sheet['tagList'])
        img = sheet['pic']
        typeOf = type['name']
        musicNum = sheet['trackCount']
        createTime = sheet['addDate'][:10]
        resultData = [id,title,desc,tagList,img,typeOf,musicNum,createTime]
        publicObj.save_to_songSheetCSV(resultData)
    print('%s歌单爬取完毕'%type['name'])

def main(pageStart,pageEnd):
    for page in range(pageStart,pageEnd+1):
        for type in typeList:
            resJson = get_json(type,page)
            parse_json(resJson,type)

def clearData():
    df = pd.read_csv('./songSheet.csv')
    print("总条数为%d" %df.shape[0])
    return df.values

def save_to_sql():
    data = clearData()
    # for sheet in data:
    #     try:
    #         SongType.objects.create(title=sheet[5],desc=sheet[2],tagList=sheet[3])
    #     except:
    #         pass
    allTypeList = SongType.objects.all()
    for sheet in data:
        try:
            for type in allTypeList:
                if sheet[5] == type.title:
                    SongSheet.objects.create(song_Type=type,title=sheet[1],sheetId=sheet[0],img=sheet[4],
                                             createTime=sheet[7],musicNum=sheet[6])
        except:
            continue
    print(allTypeList)
    print('类型，歌单保存完毕')


if __name__ == '__main__':
    publicObj = PublicUtilsFn()
    # publicObj.init_songSheet()
    # main(1,2)
    save_to_sql()