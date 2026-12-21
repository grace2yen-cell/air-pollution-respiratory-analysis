"""연도별 대기오염 농도 데이터의 컬럼명을 정리한다."""
import pandas as pd

data = pd.read_csv('../bigdataSet/baseData/연도별전체데이터셋/1)대기오염csv/대기오염(15~19).csv')

# '항목' → 'year', 오염물질명에 단위 추가
result_df = data.rename(columns={
    '항목': 'year',
    'PM10': 'PM10(㎍/m3)',
    'PM2.5': 'PM2.5(㎍/m3)',
    'SO2': 'SO2(ppm)',
    'NO2': 'NO2(ppm)',
    'O3': 'O3(ppm)',
    'CO': 'CO(ppm)'
})

print(result_df)

result_df.to_csv('../bigdataSet/baseData/연도별전체데이터셋/1)대기오염csv/대기오염_연도별_1519.csv',
                 index=False, encoding='utf-8-sig')
