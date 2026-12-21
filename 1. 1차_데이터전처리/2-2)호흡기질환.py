"""질병별 월·시도별 환자수 데이터를 하나로 합친다."""
import pandas as pd

DISEASE_CODES = ['J00', 'J30', 'J44', 'J45']


def process_disease_data(disease_code):
    """질병 코드 하나의 월·시도별 환자수 데이터를 전처리한다."""
    df = pd.read_csv(f'../bigdataSet/baseData/연도월지역별데이터셋/2)호흡기질환csv/{disease_code}_1519_월도시별.csv',
                     encoding='utf-8')

    # '2015년 1월' → year=2015, month=1
    df['year'] = df['진료년월'].str.split('년').str[0].astype(int)
    df['month'] = df['진료년월'].str.split('월').str[0].str.split('년').str[1].str.strip().astype(int)

    # 전국 합계('계') 행 제외
    df = df[df['요양기관소재지구분'] != '계']
    return df[['year', 'month', '요양기관소재지구분', f'{disease_code}(환자수)']]


def create_disease_dataset():
    """질병별 데이터를 (year, month, 시도) 기준으로 병합한다."""
    base_df = process_disease_data(DISEASE_CODES[0])
    for code in DISEASE_CODES[1:]:
        base_df = pd.merge(base_df, process_disease_data(code),
                           on=['year', 'month', '요양기관소재지구분'], how='outer')

    return base_df.rename(columns={'요양기관소재지구분': 'area'})


final_dataset = create_disease_dataset()
print(final_dataset.head())

final_dataset.to_csv('../bigdataSet/baseData/연도월지역별데이터셋/2)호흡기질환csv/호흡기질환_월지역별_1519.csv',
                     index=False, encoding='utf-8-sig')
