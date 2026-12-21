"""연도별 대기오염 데이터와 호흡기질환 데이터를 병합한다."""
import pandas as pd

pollution_df = pd.read_csv('../bigdataSet/baseData/연도별전체데이터셋/1)대기오염csv/대기오염_연도별_1519.csv')
disease_df = pd.read_csv('../bigdataSet/baseData/연도별전체데이터셋/2)호흡기질환csv/호흡기질환_연도별_1519.csv')

# '2015년' 같은 값을 정수 연도로 통일
pollution_df['year'] = pollution_df['year'].astype(str).str.replace('년', '').astype(int)
disease_df['year'] = disease_df['year'].astype(str).str.replace('년', '').astype(int)

merged_dataset = pd.merge(pollution_df, disease_df, on='year', how='outer').fillna(0)

# 컬럼 순서: year → 대기오염 → 호흡기질환
columns_order = (['year']
                 + [col for col in pollution_df.columns if col != 'year']
                 + [col for col in disease_df.columns if col != 'year'])
merged_dataset = merged_dataset[columns_order]

print(merged_dataset)

merged_dataset.to_csv('../bigdataSet/baseData/연도별전체데이터셋/3)최종데이터셋csv/연도별_최종데이터셋.csv',
                      index=False, encoding='utf-8-sig')
