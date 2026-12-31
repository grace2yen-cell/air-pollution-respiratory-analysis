"""월·시도별 최종 데이터셋을 정제하고 월별/지역별/계절별/수도권별 평균 데이터셋을 만든다."""
import pandas as pd
from sklearn.preprocessing import StandardScaler

METRO_AREAS = ['서울', '경기', '인천']

# 시도별 인구수 (단위: 천 명)
population_data = {
    '서울': 9781, '부산': 3421, '대구': 2455, '인천': 2920, '광주': 1496,
    '대전': 1524, '울산': 1158, '세종': 264, '경기': 12815, '강원': 1520,
    '충북': 1609, '충남': 2150, '전북': 1827, '전남': 1796, '경북': 2676,
    '경남': 3342, '제주': 634
}

metropolitan_population = {
    '서울': 9781, '경기': 12815, '인천': 2920,
    '비수도권': sum(pop for area, pop in population_data.items() if area not in METRO_AREAS)
}

df = pd.read_csv('../bigdataSet/baseData/연도월지역별데이터셋/3)최종데이터셋csv/월지역별_최종데이터셋.csv')

df = df.fillna(0)
df = df.rename(columns={col: col.replace('(환자수)', '') for col in df.columns if '환자수' in col})
patient_cols = ['J00', 'J30', 'J44', 'J45']
pollution_cols = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)', 'CO(ppm)']

for col in patient_cols:
    df[col] = df[col].str.replace(',', '').astype(float)

df = df.groupby(['year', 'month', 'area'], as_index=False).mean()
df['totalPatient'] = df[patient_cols].sum(axis=1)

df[pollution_cols] = StandardScaler().fit_transform(df[pollution_cols]).round(3)

df['season'] = df['month'].apply(lambda x: '봄' if x in [3, 4, 5] else '여름' if x in [6, 7, 8]
                                 else '가을' if x in [9, 10, 11] else '겨울')
df['area_type'] = df['area'].apply(lambda x: '수도권' if x in METRO_AREAS else '비수도권')

measurement_columns = pollution_cols + patient_cols + ['totalPatient']
all_patient_cols = patient_cols + ['totalPatient']


def calculate_per_capita(data, population_dict, group_col='area'):
    """환자수를 인구 10만 명당 값으로 변환한다. (인구 단위가 천 명이므로 ×100)"""
    result = data.copy()
    for area, pop in population_dict.items():
        mask = result[group_col] == area
        for col in all_patient_cols:
            result.loc[mask, col] = (result.loc[mask, col] / pop) * 100
    return result


datasets = {
    '월지역별_전체_데이터셋.csv': df,
    '월별_평균_데이터셋.csv': df.groupby('month')[measurement_columns].mean(),
    '지역별_평균_데이터셋.csv': calculate_per_capita(
        df.groupby('area')[measurement_columns].mean().reset_index(),
        population_data),
    '계절별_평균_데이터셋.csv': df.groupby('season')[measurement_columns].mean(),
}

# 수도권(서울·경기·인천 각각) vs 비수도권
df['detailed_area'] = df['area'].apply(lambda x: x if x in METRO_AREAS else '비수도권')

# 환자 수는 지역별로 합하고, 오염 농도는 평균을 낸다
monthly = df.groupby(['year', 'month', 'detailed_area'], as_index=False).agg(
    {**{c: 'mean' for c in pollution_cols}, **{c: 'sum' for c in all_patient_cols}})

datasets['상세지역별_평균_데이터셋.csv'] = calculate_per_capita(
    monthly.groupby('detailed_area')[measurement_columns].mean().reset_index(),
    metropolitan_population,
    'detailed_area'
)

for filename, data in datasets.items():
    data[pollution_cols] = data[pollution_cols].round(3)
    data[all_patient_cols] = data[all_patient_cols].round(0)
    # 'area' 컬럼이 없는 데이터셋(월별·계절별 등)은 인덱스도 함께 저장
    data.to_csv(f'../bigdataSet/baseData2/2)월지역별데이터셋/{filename}',
                index=False if 'area' in data.columns else True,
                encoding='utf-8-sig')
