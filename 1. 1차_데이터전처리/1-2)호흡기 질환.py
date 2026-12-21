"""질병별(J00, J30, J44, J45) 연도별 환자수 데이터를 하나로 합친다."""
import pandas as pd

DISEASE_CODES = ['J00', 'J30', 'J44', 'J45']


def process_disease_data(disease_code):
    """질병 코드 하나의 연도별 환자수 데이터를 전처리한다."""
    try:
        file_path = f'../bigdataSet/baseData/연도별전체데이터셋/2)호흡기질환csv/{disease_code}_15~19.csv'
        df = pd.read_csv(file_path)
        df = df.loc[:, ~df.columns.str.startswith('Unnamed')]

        # 성별·입원외래 구분 없이 전체 합계('계') 행만 사용
        df = df[df['입원외래구분'] == '계']
        df = df[df['성별구분'] == '계']
        df = df.drop(['성별구분', '입원외래구분'], axis=1)

        if '심사년도' in df.columns:
            df['심사년도'] = df['심사년도'].str.replace('년', '', regex=False)
            df = df.rename(columns={'심사년도': 'year', '환자수': f'{disease_code}(환자수)'})

        return df

    except Exception as e:
        print(f"Error processing disease code {disease_code}: {e}")
        return pd.DataFrame()


def create_combined_dataset():
    """질병별 데이터를 year 기준으로 병합한다."""
    base_df = process_disease_data(DISEASE_CODES[0])
    for code in DISEASE_CODES[1:]:
        base_df = pd.merge(base_df, process_disease_data(code), on='year', how='outer')
    return base_df


final_dataset = create_combined_dataset()
print(final_dataset)

final_dataset.to_csv('../bigdataSet/baseData/연도별전체데이터셋/2)호흡기질환csv/호흡기질환_연도별_1519.csv',
                     index=False, encoding='utf-8-sig')
