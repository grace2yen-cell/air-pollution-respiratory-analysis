"""월·시도별 대기오염 데이터와 호흡기질환 데이터를 병합한다."""
import pandas as pd

air_pollution_df = pd.read_csv('../bigdataSet/baseData/연도월지역별데이터셋/1)대기오염csv/대기오염_월지역별_1519.csv')
respiratory_disease_df = pd.read_csv('../bigdataSet/baseData/연도월지역별데이터셋/2)호흡기질환csv/호흡기질환_월지역별_1519.csv')

# 두 데이터에 모두 있는 (year, month, area)만 사용
merged_df = pd.merge(air_pollution_df, respiratory_disease_df,
                     on=['year', 'month', 'area'], how='inner')

pd.set_option('display.max_columns', None)
pd.set_option('display.max_colwidth', None)
print(merged_df.head())
print(merged_df.columns)

merged_df.to_csv('../bigdataSet/baseData/연도월지역별데이터셋/3)최종데이터셋csv/월지역별_최종데이터셋.csv',
                 index=False, encoding='utf-8-sig')
