"""연도·오염물질별 월별 도시 대기오염도 파일을 '연도-월-시도' 단위 데이터로 변환한다."""
import pandas as pd
import numpy as np

MONTH_COLS = [f'{m}월' for m in range(1, 13)]
POLLUTANTS = ['SO2', 'NO2', 'O3', 'CO', 'PM10', 'PM2.5']


def preprocess_pollution_data(df, pollutant):
    """오염물질 하나의 도시별 월별 데이터를 시도별 월평균으로 집계한다."""
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')].copy()

    # 전국 집계 행 제거
    df = df[~df['시도'].str.contains('전국', na=False)]
    if '도시' in df.columns:
        df = df[~df['도시'].str.contains('전국', na=False)]

    # 병합 셀로 비어 있는 시도명을 위 행 값으로 채움
    df['시도'] = df['시도'].ffill()

    cols_to_use = ['시도', '도시'] + [col for col in MONTH_COLS if col in df.columns]
    df = df[cols_to_use]

    # '**' 표시 값은 결측 처리, '*' 표시는 기호만 제거한 뒤 숫자로 변환
    for col in MONTH_COLS:
        if col in df.columns:
            df.loc[:, col] = df[col].apply(lambda x: np.nan if isinstance(x, str) and '**' in str(x) else x)
            df.loc[:, col] = df[col].apply(lambda x: str(x).replace('*', '') if isinstance(x, str) and '*' in str(x) else x)
            df.loc[:, col] = pd.to_numeric(df[col], errors='coerce')

    # 결측치는 같은 시도의 평균으로 대체
    for sido in df['시도'].unique():
        sido_mask = df['시도'] == sido
        for col in MONTH_COLS:
            if col in df.columns:
                sido_mean = df.loc[sido_mask, col].mean()
                df.loc[sido_mask, col] = df.loc[sido_mask, col].fillna(sido_mean)

    df_mean = df.groupby('시도')[MONTH_COLS].mean().reset_index()

    # '1월' → 'PM10_1' 형식으로 변경
    new_cols = {col: f'{pollutant}_{col.replace("월", "")}' for col in MONTH_COLS}
    return df_mean.rename(columns=new_cols)


def create_final_dataset(year):
    """한 해의 오염물질별 데이터를 합쳐 (year, month, area) 행 단위로 만든다."""
    dfs = {}
    for pollutant in POLLUTANTS:
        file_path = f'../bigdataSet/baseData/연도월지역별데이터셋/1)대기오염csv/{year}_{pollutant}.csv'
        try:
            dfs[pollutant] = preprocess_pollution_data(pd.read_csv(file_path), pollutant)
        except FileNotFoundError:
            print(f"Warning: {file_path} file not found")

    if not dfs:
        raise ValueError(f"No data files found for year {year}")

    final_df = next(iter(dfs.values()))
    for df in list(dfs.values())[1:]:
        final_df = pd.merge(final_df, df, on='시도')

    # 넓은 형식(시도 × 오염물질_월) → 긴 형식(시도·월 행)
    # PM은 정수, SO2/NO2/O3는 소수 3자리, CO는 소수 1자리로 반올림
    result_data = []
    for _, row in final_df.iterrows():
        for month in range(1, 13):
            result_data.append({
                'year': year,
                'month': month,
                'area': row['시도'],
                'PM10': int(np.round(np.nan_to_num(row[f'PM10_{month}'], 0))),
                'PM2.5': int(np.round(np.nan_to_num(row[f'PM2.5_{month}'], 0))),
                'SO2': float(round(np.nan_to_num(row[f'SO2_{month}'], 0), 3)),
                'NO2': float(round(np.nan_to_num(row[f'NO2_{month}'], 0), 3)),
                'O3': float(round(np.nan_to_num(row[f'O3_{month}'], 0), 3)),
                'CO': float(round(np.nan_to_num(row[f'CO_{month}'], 0), 1))
            })

    result_df = pd.DataFrame(result_data)
    result_df = result_df[['year', 'month', 'area', 'PM10', 'PM2.5', 'SO2', 'NO2', 'O3', 'CO']]
    return result_df.rename(columns={
        'PM10': 'PM10(㎍/m3)',
        'PM2.5': 'PM2.5(㎍/m3)',
        'SO2': 'SO2(ppm)',
        'NO2': 'NO2(ppm)',
        'O3': 'O3(ppm)',
        'CO': 'CO(ppm)'
    })


def process_all_years():
    """2015~2019년 데이터를 모두 처리해 하나의 CSV로 저장한다."""
    all_data = []
    for year in range(2015, 2020):
        print(f"Processing year {year}...")
        all_data.append(create_final_dataset(year))

    final_df = pd.concat(all_data, ignore_index=True)
    print(final_df)

    final_df.to_csv('../bigdataSet/baseData/연도월지역별데이터셋/1)대기오염csv/대기오염_월지역별_1519.csv',
                    index=False, encoding='utf-8-sig')


if __name__ == "__main__":
    process_all_years()
