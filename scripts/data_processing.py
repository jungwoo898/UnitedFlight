# -*- coding: utf-8 -*-
"""
데이터 전처리 공통 스크립트
미국 항공편 지연 데이터 분석 프로젝트

@author: 오정우
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import platform
import warnings
warnings.filterwarnings('ignore')

def setup_plotting_style():
    """시각화 스타일 설정"""
    sns.set_style("whitegrid")
    plt.figure(figsize=(12, 6))
    
    # OS별 폰트 설정
    if platform.system() == 'Windows':
        plt.rcParams['font.family'] = 'Malgun Gothic'
    elif platform.system() == 'Darwin':  # macOS
        plt.rcParams['font.family'] = 'AppleGothic'
    else:
        plt.rcParams['font.family'] = 'NanumGothic'
    
    plt.rcParams['axes.unicode_minus'] = False  # 마이너스 깨짐 방지

def load_flight_data(file_path='./backup_week_data.csv'):
    """비행 데이터 로드"""
    try:
        df = pd.read_csv(file_path)
        print(f"데이터 로드 완료: {len(df)} 행, {len(df.columns)} 열")
        return df
    except Exception as e:
        print(f"데이터 로드 오류: {e}")
        return None

def load_plane_data():
    """비행기 데이터 로드"""
    try:
        plane_df = pd.read_csv('./dataverse_files_2000-2008/plane-data.csv')
        # issue_date에서 연도 추출
        plane_df['issue_date'] = plane_df['issue_date'].dropna().astype(str).str[-4:]
        return plane_df
    except Exception as e:
        print(f"비행기 데이터 로드 오류: {e}")
        return None

def load_airports_data():
    """공항 데이터 로드"""
    try:
        airports_df = pd.read_csv('./dataverse_files_2000-2008/airports.csv')
        return airports_df
    except Exception as e:
        print(f"공항 데이터 로드 오류: {e}")
        return None

def load_carriers_data():
    """항공사 데이터 로드"""
    try:
        carriers_df = pd.read_csv('./dataverse_files_2000-2008/carriers.csv')
        return carriers_df
    except Exception as e:
        print(f"항공사 데이터 로드 오류: {e}")
        return None

def preprocess_flight_data(df):
    """비행 데이터 전처리"""
    if df is None:
        return None
    
    # 지연 데이터만 필터링 (양수 값만)
    df = df[df['ArrDelay'] >= 0]
    
    # 결측값 제거
    df = df.dropna()
    
    print(f"전처리 완료: {len(df)} 행")
    return df

def create_weekday_mapping():
    """요일 매핑 생성"""
    weekday_map = {
        1: '월요일',
        2: '화요일', 
        3: '수요일',
        4: '목요일',
        5: '금요일',
        6: '토요일',
        7: '일요일'
    }
    return weekday_map

def save_figure(filename, dpi=300):
    """그래프 저장"""
    plt.savefig(f'./results/figures/{filename}', dpi=dpi, bbox_inches='tight')
    print(f"그래프 저장 완료: {filename}")

def print_data_info(df, title="데이터 정보"):
    """데이터 정보 출력"""
    print(f"\n=== {title} ===")
    print(f"행 수: {len(df):,}")
    print(f"열 수: {len(df.columns)}")
    print(f"메모리 사용량: {df.memory_usage(deep=True).sum() / 1024**2:.2f} MB")
    print("\n=== 컬럼 정보 ===")
    print(df.info())
    print("\n=== 기술 통계 ===")
    print(df.describe())

if __name__ == "__main__":
    # 데이터 로드 테스트
    print("데이터 전처리 스크립트 테스트")
    
    # 비행 데이터 로드
    df = load_flight_data()
    if df is not None:
        df = preprocess_flight_data(df)
        print_data_info(df, "전처리된 비행 데이터")
    
    # 비행기 데이터 로드
    plane_df = load_plane_data()
    if plane_df is not None:
        print(f"비행기 데이터: {len(plane_df)} 행")
    
    # 공항 데이터 로드
    airports_df = load_airports_data()
    if airports_df is not None:
        print(f"공항 데이터: {len(airports_df)} 행")
    
    # 항공사 데이터 로드
    carriers_df = load_carriers_data()
    if carriers_df is not None:
        print(f"항공사 데이터: {len(carriers_df)} 행") 