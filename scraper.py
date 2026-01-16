# spotify 차트 긁어오는 간단한 스크래퍼
# 작성자: Park Min Seo (2011)
# 파이썬 연습 + 과제용

import requests
from bs4 import BeautifulSoup
import json
import csv
import time
import os
from datetime import datetime


class Song:
    def __init__(self, r, t, a, s):
        self.rank = r
        self.title = t
        self.artist = a
        self.streams = s


def get_chart(kind="daily", country="global"):
    url = f"https://kworb.net/spotify/{kind}_{country}.html"
    print("fetch:", url)

    try:
        res = requests.get(
            url,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=10
        )
    except:
        print("접속 실패")
        return []

    soup = BeautifulSoup(res.text, "html.parser")
    table = soup.find("table")
    if table is None:
        print("테이블 없음")
        return []

    rows = table.find_all("tr")
    result = []

    for i in range(1, min(101, len(rows))):
        cols = rows[i].find_all("td")
        if len(cols) < 2:
            continue

        text = cols[0].get_text(strip=True)
        streams = cols[1].get_text(strip=True)

        if " - " in text:
            artist, title = text.split(" - ", 1)
        else:
            title = text
            artist = "unknown"

        result.append(Song(i, title, artist, streams))

        # 너무 빨리 긁으면 안될거 같아서
        time.sleep(0.01)

    return result


def save_json(data, path):
    out = []
    for s in data:
        out.append({
            "rank": s.rank,
            "title": s.title,
            "artist": s.artist,
            "streams": s.streams
        })

    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)


def save_csv(data, path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "title", "artist", "streams"])
        for s in data:
            w.writerow([s.rank, s.title, s.artist, s.streams])


if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)

    print("spotify 글로벌 daily 차트 가져오는중...")
    songs = get_chart("daily", "global")

    if not songs:
        print("실패")
        exit()

    for s in songs[:5]:
        print(s.rank, s.artist, "-", s.title)

    today = datetime.now().strftime("%Y%m%d")
    save_json(songs, f"out/spotify_{today}.json")
    save_csv(songs, f"out/spotify_{today}.csv")

    print("저장 완료")
