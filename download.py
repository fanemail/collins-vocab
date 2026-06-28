import json
import urllib.request
import urllib.parse
import time
import os

BASE_DIR = r"E:\collins-vocab"
AUDIO_DIR = os.path.join(BASE_DIR, "audio")
VOCAB_FILE = os.path.join(BASE_DIR, "vocabulary.json")

with open(VOCAB_FILE, encoding="utf-8") as f:
    vocab = json.load(f)

words = vocab["words"]
total = len(words)
downloaded = 0
failed = []

for i, w in enumerate(words):
    word = w["word"]
    audio_file = os.path.join(AUDIO_DIR, f"{word}.mp3")
    
    if os.path.exists(audio_file):
        continue
    
    url = f"https://dict.youdao.com/dictvoice?audio={urllib.parse.quote(word)}&type=2"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            with open(audio_file, "wb") as f_out:
                f_out.write(r.read())
        downloaded += 1
    except:
        failed.append(word)
    
    if (i + 1) % 50 == 0:
        print(f"進度：{i+1}/{total}，已下載：{downloaded}，失敗：{len(failed)}")
    
    time.sleep(0.3)

print(f"完成！下載：{downloaded}，失敗：{len(failed)}")
if failed:
    print(f"失敗單詞：{failed[:20]}")