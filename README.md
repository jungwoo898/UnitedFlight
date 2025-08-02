# 🛩️ 미국 항공편 지연 데이터 분석 (1987-2008)

## 📋 프로젝트 개요

이 프로젝트는 1987년부터 2008년까지 22년간의 미국 항공편 데이터를 분석하여 항공 지연 패턴, 요인, 트렌드를 탐색하는 데이터 분석 프로젝트입니다.

## 🎯 분석 목표

- **요일별 지연 패턴 분석**: 어떤 요일에 지연이 가장 많이 발생하는지
- **비행기 연도별 지연 분석**: 비행기 제조연도와 지연의 상관관계
- **시계열 분석**: 22년간의 지연 트렌드 변화
- **항공사별 지연 비교**: 주요 항공사의 지연 성과 분석

## 📊 데이터셋 설명

### 주요 데이터 파일
- **비행 데이터**: 1987-2008년 항공편 정보 (약 12GB)
- **공항 정보**: 미국 내 공항 데이터 (3,378개 공항)
- **항공사 정보**: 항공사 코드 및 정보 (1,493개 항공사)
- **비행기 정보**: 비행기 제조사, 모델, 제조연도 등 (5,031개 항공기)

### 주요 변수
- `ArrDelay`: 도착 지연 시간 (분)
- `DayOfWeek`: 요일 (1=월요일, 7=일요일)
- `TailNum`: 비행기 꼬리 번호
- `DepTime`: 실제 출발 시간
- `UniqueCarrier`: 항공사 코드
- `Origin/Dest`: 출발/도착 공항

## 🔍 주요 분석 결과

### 1. 요일별 지연 패턴
- **가장 지연이 많은 요일**: 금요일
- **가장 지연이 적은 요일**: 화요일
- 주말보다 평일의 지연이 더 빈번함

### 2. 비행기 연도별 지연 분석
- 최신 비행기(2000년대)가 오래된 비행기(1980-90년대)보다 지연이 적음
- 기술 발전에 따른 안정성 향상 확인

### 3. 시계열 트렌드
- 22년간 전반적인 지연 감소 추세
- 2001년 9/11 사건 이후 일시적 지연 증가
- 2000년대 중반부터 지연 개선

## 📁 프로젝트 구조

```
📦 미국 항공편 지연 데이터 분석
├── 📄 README.md                    # 프로젝트 개요
├── 📄 requirements.txt              # 필요한 패키지 목록
├── 📁 data/                        # 데이터 파일들
│   ├── 📁 dataverse_files_1987-1999/
│   ├── 📁 dataverse_files_2000-2008/
│   └── 📄 backup_week_data.csv
├── 📁 notebooks/                   # Jupyter 노트북
│   ├── 📄 01_data_exploration.ipynb
│   ├── 📄 02_weekday_analysis.ipynb
│   ├── 📄 03_aircraft_analysis.ipynb
│   └── 📄 04_time_series_analysis.ipynb
├── 📁 scripts/                     # 분석 스크립트
│   ├── 📄 first_question.py
│   ├── 📄 second_question.py
│   └── 📄 data_processing.py
├── 📁 results/                     # 분석 결과
│   ├── 📁 figures/                 # 시각화 결과
│   └── 📁 reports/                 # 분석 보고서
└── 📄 .gitignore                   # Git 제외 파일
```

## 🚀 사용 방법

### 1. 환경 설정
```bash
pip install -r requirements.txt
```

### 2. 데이터 다운로드
- 데이터는 [Harvard Dataverse](https://dataverse.harvard.edu/dataset.xhtml?persistentId=doi:10.7910/DVN/HG7NV7)에서 다운로드
- `data/` 폴더에 압축 해제

### 3. 분석 실행
```bash
# 요일별 분석
python scripts/first_question.py

# 비행기 연도별 분석
python scripts/second_question.py
```

## 📈 주요 시각화

- 요일별 지연 분포 히스토그램
- 비행기 제조연도별 지연 빈도
- 22년간 지연 트렌드 시계열 그래프
- 항공사별 지연 성과 비교

## 🛠️ 기술 스택

- **Python**: pandas, numpy, matplotlib, seaborn
- **데이터 처리**: 대용량 CSV 파일 처리
- **시각화**: matplotlib, seaborn
- **분석**: 통계적 분석 및 패턴 탐색

## 📊 데이터 크기

- **총 데이터 크기**: 약 12GB
- **기간**: 1987-2008년 (22년)
- **레코드 수**: 수천만 건의 항공편 데이터
- **변수 수**: 29개 주요 변수

## 🤝 기여 방법

1. 이 저장소를 포크합니다
2. 새로운 브랜치를 생성합니다 (`git checkout -b feature/amazing-feature`)
3. 변경사항을 커밋합니다 (`git commit -m 'Add amazing feature'`)
4. 브랜치에 푸시합니다 (`git push origin feature/amazing-feature`)
5. Pull Request를 생성합니다

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다. 자세한 내용은 `LICENSE` 파일을 참조하세요.

## 👨‍💻 작성자

**오정우** - 데이터 분석가

---

⭐ 이 프로젝트가 도움이 되었다면 스타를 눌러주세요! 