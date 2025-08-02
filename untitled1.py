# -*- coding: utf-8 -*-
"""
Created on Fri Feb 28 12:07:47 2025

@author: Admin
"""

## 전처리가 끝났다고 가정하고
week = df_flight['DayOfWeek'].value_counts().sort_index()

import matplotlib.pyplot as plt
import seaborn as sns

그래프 스타일 설정
sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

x_values = week.index
y_values = week.values

선 그래프 그리기
plt.plot(x_values, y_values, marker="o", linestyle="-", color="b", linewidth=2, markersize=8)

그래프 제목 및 레이블 설정
plt.title("요일별 데이터 시각화", fontsize=14, fontweight="bold")
plt.xlabel("요일", fontsize=12)
plt.ylabel("지연 비행기 수", fontsize=12)

데이터 값 표시
for i, value in enumerate(values):
    plt.text(i, value, f"{value:,}", ha="center", va="bottom", fontsize=10, color="black")
    
plt.text(data = df_flight, '컬럼명', '컬럼값', ha="center", va="bottom", fontsize=10, color="black")

x축 회전 (가독성 증가)
plt.xticks(rotation=45)

그래프 출력
plt.show()




### 시간대 전처리


time = df_flight['DayOfWeek'] = df_flight['DayOfWeek'].str[:-2].value_counts().sort_index()

### 시간대 그래프

그래프 스타일 설정
sns.set_style("whitegrid")
plt.figure(figsize=(12, 6))

x_values = time.index
y_values = time.values

선 그래프 그리기
plt.plot(x_values, y_values, marker="o", linestyle="-", color="b", linewidth=2, markersize=8)

그래프 제목 및 레이블 설정
plt.title("시간대별 데이터 시각화", fontsize=14, fontweight="bold")
plt.xlabel("시간대", fontsize=12)
plt.ylabel("지연 비행기 수", fontsize=12)

x축 회전 (가독성 증가)
plt.xticks(rotation=45)

그래프 출력
plt.show()





df_1987 = pd.read_csv('./dataverse_files_1987-1999/1987.csv', usecols=['ArrDelay', ' DayOfWeek','Tailnum','Deptime'])
df_1988 = pd.read_csv('./dataverse_files_1987-1999/1988.csv')
df_1989 = pd.read_csv('./dataverse_files_1987-1999/1989.csv')
df_1990 = pd.read_csv('./dataverse_files_1987-1999/1990.csv')
df_1991 = pd.read_csv('./dataverse_files_1987-1999/1991.csv')
df_1992 = pd.read_csv('./dataverse_files_1987-1999/1992.csv')
df_1993 = pd.read_csv('./dataverse_files_1987-1999/1993.csv')
df_1994 = pd.read_csv('./dataverse_files_1987-1999/1994.csv')
df_1995 = pd.read_csv('./dataverse_files_1987-1999/1995.csv')
df_1996 = pd.read_csv('./dataverse_files_1987-1999/1996.csv')
df_1997 = pd.read_csv('./dataverse_files_1987-1999/1997.csv')
df_1998 = pd.read_csv('./dataverse_files_1987-1999/1998.csv')
df_1999 = pd.read_csv('./dataverse_files_1987-1999/1999.csv')

df_2000 = pd.read_csv('./dataverse_files_2000-2008/2000.csv')
df_2001 = pd.read_csv('./dataverse_files_2000-2008/2001.csv', encoding='latin-1', low_memory=False)
df_2002 = pd.read_csv('./dataverse_files_2000-2008/2002.csv', encoding='latin-1', low_memory=False)
df_2003 = pd.read_csv('./dataverse_files_2000-2008/2003.csv')
df_2004 = pd.read_csv('./dataverse_files_2000-2008/2004.csv')
df_2005 = pd.read_csv('./dataverse_files_2000-2008/2005.csv')
df_2006 = pd.read_csv('./dataverse_files_2000-2008/2006.csv')
df_2007 = pd.read_csv('./dataverse_files_2000-2008/2007.csv')
df_2008 = pd.read_csv('./dataverse_files_2000-2008/2008.csv')
