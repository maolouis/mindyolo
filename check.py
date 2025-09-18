import numpy as np
import os

# 修改成你的缓存文件路径
cache_file = "/home/maoluois/mindspore/mindyolo/FishData/train.cache.npy"

if not os.path.exists(cache_file):
    raise FileNotFoundError(f"未找到 {cache_file}，请确认路径是否正确！")

# 加载缓存
cache = np.load(cache_file, allow_pickle=True).item()

print(f"📊 数据缓存文件信息: {cache_file}")
print(f"包含图片数量: {len(cache)}\n")

cls_count = {}
box_wh = []

for k, v in cache.items():
    if isinstance(v, dict) and "labels" in v:
        labels = v["labels"]  # 每行 [cls, x, y, w, h]
        for label in labels:
            cls = int(label[0])
            w, h = label[3], label[4]
            cls_count[cls] = cls_count.get(cls, 0) + 1
            box_wh.append((w, h))

print("📌 类别分布（类别ID: 数量）")
for cls, cnt in sorted(cls_count.items()):
    print(f" - 类别 {cls}: {cnt} 个框")

if box_wh:
    ws, hs = zip(*box_wh)
    print(f"\n📐 框宽度范围: {min(ws):.4f} ~ {max(ws):.4f}")
    print(f"📐 框高度范围: {min(hs):.4f} ~ {max(hs):.4f}")
    print(f"平均宽度: {np.mean(ws):.4f}, 平均高度: {np.mean(hs):.4f}")
