# -*- coding: utf-8 -*-
"""
Created on Fri Feb 28 15:33:24 2025

@author: Admin
"""

import matplotlib.pyplot as plt
import seaborn as sns

df_flight = pd.read_csv('./backup_week_data.csv')

# 비행기 명을 비행기 출시연도와 연결
key: 'tailnum'
usecols = ['tailnum', 'issue_date']
air = pd.read_csv('./dataverse_files_2000-2008/plane-data.csv', usecols=usecols).dropna()
air.info()
air['issue_date'] = air['issue_date'].dropna().astype(str).str[-4:]
result = dict(zip(air['tailnum'], air['issue_date']))
print(result)


df_flight['TailNum'] = df_flight['TailNum'].map(result)

print(df_other)

df_flight.isna().sum()


df_flight.dropna()
plane = df_flight['TailNum'].value_counts().sort_index(ascending=True)

plt.figure(figsize=(12,6))

sns.barplot(x = plane.index, y = plane.values, hue = plane.index, palette = 'RdGy')
                                
plt.title('', fontsize=16)
plt.xlabel('비행기년도', fontsize=14)
plt.ylabel('지연 비행기 수', fontsize=14)

plt.grid(axis='x') # x를 기준으로 grid 그리겠다
plt.show()



import matplotlib.pyplot as plt
import seaborn as sns
import platform

# Seaborn 테마 설정: 스타일, 폰트 크기 등을 한 번에 조정
sns.set_theme(style="whitegrid", font_scale=1.2)

plt.figure(figsize=(14, 7))  # 그래프 크기 조정

# OS별 폰트 설정
if platform.system() == 'Windows':
    plt.rcParams['font.family'] = 'Malgun Gothic'
elif platform.system() == 'Darwin':  # macOS
    plt.rcParams['font.family'] = 'AppleGothic'
else:
    plt.rcParams['font.family'] = 'NanumGothic'

plt.rcParams['axes.unicode_minus'] = False

# plane은 Series 형태로, index에 '비행기년도', values에 '지연 비행기 수'가 있다고 가정
# 필요하면 plane = plane.sort_index() 등을 통해 연도를 오름차순 정렬
# 예: plane = plane.sort_index()

# 바 차트: hue 없이, palette='RdGy' 사용
sns.barplot(x=plane.index, y=plane.values, palette='RdGy', edgecolor='black')

# 제목, 축 라벨
plt.title("연도별 지연 비행기 수", fontsize=18, fontweight='bold', pad=15)
plt.xlabel("비행기년도", fontsize=14, labelpad=10)
plt.ylabel("지연 비행기 수", fontsize=14, labelpad=10)

# x축 라벨이 많을 경우 보기 쉽게 회전
plt.xticks(rotation=45)

# 상단, 오른쪽 스파인 제거
sns.despine()

# grid는 y축 기준으로 표시(막대 그래프에는 y축 기준 그리드가 보통 가독성이 좋음)
plt.grid(axis='y', alpha=0.5)

# 그래프와 주변 레이아웃 자동 조정
plt.tight_layout()

plt.show()