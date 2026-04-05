import os
import numpy as np
import tensorflow as tf
from tensorflow.keras.layers import Input, Embedding, Flatten, Concatenate, Dense
from tensorflow.keras.models import Model

from user.models import RateSong
from music.models import Song

def predict(user_id_to_predict: int, top_k: int = 8):
    # 1. 读取评分数据
    qs = RateSong.objects.all().values_list('user_id', 'song_id', 'rate')
    if not qs:
        return []

    user_ids, item_ids, ratings = zip(*qs)
    user_ids = np.array(user_ids, dtype=np.int32)
    item_ids = np.array(item_ids, dtype=np.int32)
    ratings = np.array(ratings, dtype=np.float32)

    num_users = user_ids.max() + 1
    num_items = item_ids.max() + 1

    # 2. 构建 NCF 模型
    latent_dim = 10

    user_in = Input(shape=(1,), name='user')
    item_in = Input(shape=(1,), name='item')

    user_emb = Embedding(num_users, latent_dim)(user_in)
    item_emb = Embedding(num_items, latent_dim)(item_in)

    user_vec = Flatten()(user_emb)
    item_vec = Flatten()(item_emb)

    concat = Concatenate()([user_vec, item_vec])
    x = Dense(64, activation='relu')(concat)
    x = Dense(32, activation='relu')(x)
    output = Dense(1, activation='linear')(x)

    model = Model(inputs=[user_in, item_in], outputs=output)
    model.compile(optimizer='adam', loss='mse')

    # 3. 训练
    model.fit([user_ids, item_ids], ratings,
              epochs=10, batch_size=256, verbose=0)

    # 4. 生成推荐
    if user_id_to_predict >= num_users:
        print("用户 ID 超出范围")
        return []

    # 用户已评分的歌曲
    rated = set(RateSong.objects.filter(user_id=user_id_to_predict)
                .values_list('song_id', flat=True))

    # 预测所有歌曲的评分
    items = np.arange(num_items)
    user_arr = np.full_like(items, user_id_to_predict)
    scores = model.predict([user_arr, items], verbose=0).flatten()

    # 取 top_k 个未评分的
    cand = [(i, s) for i, s in enumerate(scores) if i not in rated]
    top_items = sorted(cand, key=lambda x: x[1], reverse=True)[:top_k]
    top_ids = [i for i, _ in top_items]

    return list(Song.objects.filter(songId__in=top_ids))

if __name__ == '__main__':
    import django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', '个性化音乐推荐系统.settings')
    django.setup()
    print(predict(1))