import json
import urllib.request
import time
import os

BASE_DIR = r"E:\collins-vocab"
VOCAB_FILE = os.path.join(BASE_DIR, "vocabulary.json")

def fetch_meaning(word):
    url = f"https://dict.youdao.com/jsonapi?q={urllib.parse.quote(word)}&le=eng&keyfrom=dict.top"
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=10) as r:
            data = json.loads(r.read().decode("utf-8"))
        entries = data.get("ec", {}).get("word", [{}])[0].get("trs", [])
        meanings = []
        for tr in entries[:3]:
            pos = tr.get("pos", "")
            m = tr.get("tr", [{}])[0].get("l", {}).get("i", [{}])
            text = m[0] if isinstance(m[0], str) else m[0].get("str", "")
            if text:
                meanings.append(f"({pos}) {text}" if pos else text)
        return " / ".join(meanings)
    except:
        return ""

with open(VOCAB_FILE, encoding="utf-8") as f:
    vocab = json.load(f)

words = vocab["words"]
total = len(words)
updated = 0

for i, w in enumerate(words):
    if w["meaning"]:
        continue
    meaning = fetch_meaning(w["word"])
    w["meaning"] = meaning
    if meaning:
        updated += 1
    if (i + 1) % 50 == 0:
        with open(VOCAB_FILE, "w", encoding="utf-8") as f:
            json.dump(vocab, f, ensure_ascii=False, indent=2)
        print(f"進度：{i+1}/{total}，已保存")
    time.sleep(0.5)

with open(VOCAB_FILE, "w", encoding="utf-8") as f:
    json.dump(vocab, f, ensure_ascii=False, indent=2)
print(f"完成！成功抓取 {updated} 個釋義")