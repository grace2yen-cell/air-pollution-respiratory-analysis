"""연도별 최종 데이터셋을 분석용으로 정제한다.
- 환자수: 숫자형 변환 + 총 환자수(totalPatient) 추가
- 대기오염: Z-score 표준화
"""
import pandas as pd

POLLUTANT_COLUMNS = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)', 'CO(ppm)']
DISEASE_CODES = ['J00', 'J30', 'J44', 'J45']

merged_dataset = pd.read_csv('../bigdataSet/baseData/연도별전체데이터셋/3)최종데이터셋csv/연도별_최종데이터셋.csv')

# '1,234,567' 같은 문자열 → 정수
patient_columns = [col for col in merged_dataset.columns if '환자수' in col]
for col in patient_columns:
    merged_dataset[col] = merged_dataset[col].astype(str).str.replace(',', '').astype(float).fillna(0).astype(int)

# Z-score 표준화
for col in POLLUTANT_COLUMNS:
    merged_dataset[col] = pd.to_numeric(merged_dataset[col], errors='coerce')
    merged_dataset[col] = ((merged_dataset[col] - merged_dataset[col].mean()) / merged_dataset[col].std()).round(2)

merged_dataset = merged_dataset.fillna(0)

columns_order = (['year'] + POLLUTANT_COLUMNS
                 + [col for col in merged_dataset.columns if col not in ['year'] + POLLUTANT_COLUMNS])
merged_dataset = merged_dataset[columns_order]

# 'J00(환자수)' → 'J00'
merged_dataset.rename(columns=lambda x: x.replace('(환자수)', ''), inplace=True)

for col in DISEASE_CODES:
    merged_dataset[col] = pd.to_numeric(merged_dataset[col], errors='coerce').fillna(0)
merged_dataset['totalPatient'] = merged_dataset[DISEASE_CODES].sum(axis=1)

print(merged_dataset)

# 표준화 확인용 (평균 ≈ 0, 표준편차 ≈ 1)
print("대기오염물질 데이터의 평균과 표준편차:")
for col in POLLUTANT_COLUMNS:
    print(f"{col}: 평균 = {merged_dataset[col].mean():.2f}, 표준편차 = {merged_dataset[col].std():.2f}")

merged_dataset.to_csv('../bigdataSet/baseData2/1)연도별데이터셋/연도별_전체_데이터셋.csv',
                      index=False, encoding='utf-8-sig')
