import re
import pandas as pd
from pathlib import Path

base = Path(__file__).parent
df = pd.read_json(base / "en-ar/train.jsonl", lines=True)
print("Avant :", len(df))

df = df.dropna().drop_duplicates()
df = df[df.en.str.split().str.len().between(3, 200)]
nums = lambda s: sorted(re.findall(r"\d+", s))
df = df[df.en.map(nums) == df.ar.map(nums)]

print("Après :", len(df))
df.to_json(base / "en-ar/train_clean.jsonl", orient="records", lines=True, force_ascii=False)