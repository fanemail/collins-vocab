import pandas as pd
import json
import os

BASE_DIR = r"E:\collins-vocab"
FILES = {"Level5": "level5.xlsx", "Level4": "level4.xlsx", "Level3": "level3.xlsx"}
GROUP_SIZE = 50
words = []
word_id = 1

for level_name, filename in FILES.items():
    path = os.path.join(BASE_DIR, filename)
    df = pd.read_excel(path, header=None)
    level_words = [str(v).strip() for v in df[0] if str(v).strip() and str(v).strip() != 'nan']
    for i, word in enumerate(level_words):
        group_num = (i // GROUP_SIZE) + 1
        group_id = f"{level_name}-G{group_num:02d}"
        words.append({"id": word_id, "word": word, "meaning": "", "level": level_name, "audio": f"{word}.mp3", "group_id": group_id})
        word_id += 1

data = {"meta": {"total": len(words), "group_size": GROUP_SIZE}, "words": words}
with open(os.path.join(BASE_DIR, "vocabulary.json"), "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print(f"完成！共 {len(words)} 個詞")