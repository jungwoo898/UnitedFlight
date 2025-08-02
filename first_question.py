# -*- coding: utf-8 -*-
"""
Created on Fri Feb 28 09:59:29 2025

@author: 오정우
--1번 코드--
"""
# 파일병합
import pandas as pd
import time

sleep_time = 300

usecols = ['ArrDelay', 'DayOfWeek', 'TailNum', 'DepTime']

dfs_1987_1999 = []
dfs_2000_2008 = []

# 1987 ~ 1999 파일 읽기
for year in range(1987, 2000):
    try:
        print(f"{year}년 데이터 읽는 중...")
        df = pd.read_csv(f'./dataverse_files_1987-1999/{year}.csv', usecols=usecols).dropna()
        dfs_1987_1999.append(df)
        print(f"{year}년 데이터 완료!")
        time.sleep(sleep_time)
    except Exception as e:
        print(f"오류 발생: {year}년 데이터에서 오류 발생 - {e}")
        continue

# 2000 ~ 2008 파일 읽기
for year in range(2000, 2009):
    try:
        print(f"{year}년 데이터 읽는 중...")
        if year in [2001, 2002]:  # 인코딩 문제 있는 파일
            df = pd.read_csv(f'./dataverse_files_2000-2008/{year}.csv', 
                             encoding='latin-1', low_memory=False, usecols=usecols).dropna()
        else:
            df = pd.read_csv(f'./dataverse_files_2000-2008/{year}.csv', usecols=usecols).dropna()
        
        dfs_2000_2008.append(df)
        print(f"{year}년 데이터 완료!)
        time.sleep(sleep_time)
    except Exception as e:
        print(f"오류 발생: {year}년 데이터에서 오류 발생- {e}")
        continue

# 데이터프레임 합치기
df_flight = pd.concat(dfs_1987_1999 + dfs_2000_2008, ignore_index=True)


df_flight = pd.read_csv('./backup_week_data.csv')

print(df_flight.head())
print("전체 데이터 개수:", len(df_flight))


# 공통 전처리
df_flight = df_flight[df_flight['ArrDelay'] >= 0]
# 요일 기준 전처리



week = df_flight['DayOfWeek'].value_counts()
print(week.head())

week = week.reindex(range(1, 8))

# 라이브러리 임포트
import matplotlib.pyplot as plt
import seaborn as sns
import matplotlib.font_manager as fm
import platform


sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False  # 마이너스 깨짐 방지


x_values = week.index
y_values = week.values


plt.bar(x_values, y_values, color="skyblue", edgecolor="black")
  # y축 최소값 설정 (예: 100부터 시작)


plt.ylim(1250000, max(y_values) + 200000)


plt.title("요일별 데이터 시각화", fontsize=14, fontweight="bold")
plt.xlabel("요일", fontsize=12)
plt.ylabel("지연 비행기 수", fontsize=12)


day_labels = ['일', '월', '화', '수', '목', '금', '토']
plt.xticks(ticks=range(1, 8), labels=day_labels)

plt.show()

plt.ylim(3250000, max(y_values) + 200000)

# DepTime을 문자열로 변환 후 hh만 추출
df_flight['DepTime'] = df_flight['DepTime'].dropna().astype(int).astype(str).str.zfill(4).str[:-2]

# hh별 빈도수 구하고 정렬
time = df_flight['DepTime'].value_counts().sort_index()
print(time)


### 시간대 그래프

sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False 

x_values = time.index
y_values = time.values


plt.plot(x_values, y_values, marker="o", linestyle="-", color="b", linewidth=2, markersize=8)


plt.title("시간대별 비행기 지연", fontsize=14, fontweight="bold")
plt.xlabel("시간대", fontsize=12)
plt.ylabel("지연 비행기 수", fontsize=12)


plt.show()


print(week.sample(5))


df_flight.to_csv('backup_week_data.csv', index=False)

week.to_pickle('week_data_backup.pkl')


pd.df_flight[]



import matplotlib.pyplot as plt
import seaborn as sns
import platform

# 그래프 스타일 설정
plt.style.use("ggplot")  # 혹은 다른 스타일: 'ggplot', 'fivethirtyeight', etc.
plt.figure(figsize=(12, 7))         # 그래프 크기 조정

# OS별 폰트 설정
if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False  # 마이너스 깨짐 방지

# 가상의 예시 데이터 (사용 중인 week 변수 대체)
# x_values = week.index
# y_values = week.values
# 실제로는 위 두 변수를 사용하세요.
import numpy as np

x_values = week.index
y_values = week.values

day_labels = ['일', '월', '화', '수', '목', '금', '토']

# Seaborn 컬러 팔레트 사용 (예: "Blues")
colors = sns.color_palette("Blues", len(x_values))

# 바 차트 생성
bars = plt.bar(x_values, y_values, color=colors, edgecolor="black")

# y축 범위 설정
plt.ylim(1_250_000, max(y_values) + 200_000)

# 막대 위에 값 표시
for x, y in zip(x_values, y_values):
    # f"{y:,}" -> 천 단위 콤마 표시
    plt.text(x, y + 30_000, f"{y:,}", ha='center', va='bottom', fontsize=10)

# 축, 타이틀 설정
plt.title("요일별 데이터 시각화", fontsize=16, fontweight="bold")
plt.xlabel("요일", fontsize=13)
plt.ylabel("지연 비행기 수", fontsize=13)

# x축 라벨 설정 (요일)
plt.xticks(ticks=x_values, labels=day_labels, fontsize=11)

# 상단, 오른쪽 축 제거
sns.despine()

# 레이아웃 자동 조정
plt.tight_layout()

# 그래프 표시
plt.show()




#--------------------------------
import matplotlib.pyplot as plt
import seaborn as sns
import platform

# 스타일 설정
sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

# OS별 폰트 설정
if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False

x_values = time.index
y_values = time.values
# x_values, y_values는 이미 정의되어 있다고 가정
# x_values = time.index
# y_values = time.values

# 라인 차트 (선, 마커 설정)
plt.plot(x_values, y_values, 
         marker="o", linestyle="-", color="blue", 
         linewidth=2, markersize=8, label="지연")

# 라인 아래 영역 채우기
plt.fill_between(x_values, y_values, color="blue", alpha=0.1)

# 각 포인트 위에 값 표시
for x, y in zip(x_values, y_values):
    plt.text(x, y + (max(y_values)*0.01),  # 살짝 위에 표시
             f"{y:,}",                    # 천 단위 콤마
             ha='center', va='bottom', fontsize=10, color="black")

# 제목, 축 라벨 설정
plt.title("시간대별 비행기 지연", fontsize=16, fontweight="bold")
plt.xlabel("시간대", fontsize=12)
plt.ylabel("지연 비행기 수", fontsize=12)

# y축 범위 (최대값보다 약간 여유 있게)
plt.ylim(0, max(y_values) + max(y_values)*0.1)

# 상단/오른쪽 테두리 제거
sns.despine()

# 범례 표시 (필요 없는 경우 삭제 가능)
plt.legend()

# 자동 레이아웃 조정
plt.tight_layout()

# 그래프 표시
plt.show()


import matplotlib.pyplot as plt
import seaborn as sns
import platform

# Seaborn 테마 설정: 스타일, 폰트 크기 등을 한 번에
sns.set_theme(style="whitegrid", font_scale=1.2)

plt.figure(figsize=(14, 8))  # 그래프 크기 조정

# OS별 폰트 설정
if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False

# x_values, y_values는 이미 정의되어 있다고 가정
# 예시로 x_values = [0,1,2,...,24], y_values = [값,...] 이라고 가정
# x_values = time.index
# y_values = time.values

# 예시 색상 팔레트 중 하나 선택
# (다른 팔레트: "coolwarm", "viridis", "rocket", "mako", "flare" 등)
color = sns.color_palette("coolwarm", 10)[2]  

# 라인 차트 그리기
plt.plot(x_values, y_values, 
         marker="o", linestyle="-", color=color, 
         linewidth=2.5, markersize=9, label="지연")

# 라인 아래 영역 채우기
plt.fill_between(x_values, y_values, color=color, alpha=0.2)

# 각 포인트 위에 값(라벨) 표시
for x, y in zip(x_values, y_values):
    plt.text(x, y + (max(y_values)*0.01),  # y값보다 약간 위에 표시
             f"{y:,}",                    # 천 단위 콤마
             ha='center', va='bottom', fontsize=10, color="black")

# 제목, 축 라벨
plt.title("시간대별 비행기 지연", fontsize=18, fontweight="bold", pad=15)
plt.xlabel("시간대", fontsize=14, labelpad=10)
plt.ylabel("지연 비행기 수", fontsize=14, labelpad=10)

# y축 범위: 최대값보다 조금 여유 있게
plt.ylim(0, max(y_values) * 1.15)

# x축 눈금(시간대) 직접 지정 (0시, 1시, ... 24시 등)
# 필요하면 문자열 라벨로 변경 가능 (예: [f"{i}시" for i in x_values])
plt.xticks(x_values)

# 상단, 오른쪽 축 제거
sns.despine()

# 범례 위치(오른쪽 상단)
plt.legend(loc='upper right', fontsize=12)

# 자동 레이아웃 조정
plt.tight_layout()

# 그래프 표시
plt.show()
