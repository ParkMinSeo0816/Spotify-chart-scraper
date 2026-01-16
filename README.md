# spotify-chart-scraper

Spotify 차트 데이터를 Python으로 가져오는 간단한 스크래퍼입니다.  
파이썬 연습 + 과제용으로 만들었습니다.

kworb.net에 있는 Spotify 차트 페이지를 사용합니다.

## install

```bash
pip install requests beautifulsoup4
```

## usage

```bash
python scraper.py
```

실행하면 Spotify 차트 데이터를 가져와서
out/ 폴더에 JSON, CSV 파일로 저장합니다.

## 기능

- Spotify 차트 수집
- 국가별 차트 제공함
- 상위 100곡만 저장
- JSON 랑 CSV 파일 생성

## output

- `out/spotify_YYYYMMDD.json`
- `out/spotify_YYYYMMDD.csv`

## countries

- global
- kr
- us
- jp
- gb
- 등 (kworb에서 지원하는 국가 코드)

## note

학습용 코드입니다.
너무 자주 실행하면 사이트에 부담될 수 있어서 딜레이가 있습니다.

## author

Park Min Seo (2011)
