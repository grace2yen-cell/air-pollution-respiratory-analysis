"""2차 전처리 결과(월별·지역별·계절별·수도권별): 표준화된 대기오염물질과 환자 수 관계."""
import pandas as pd
import matplotlib.pyplot as plt

plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False

DATA_DIR = '../bigdataSet/baseData2/2)월지역별데이터셋'
monthly_processed_df = pd.read_csv(f'{DATA_DIR}/월별_평균_데이터셋.csv')
area_processed_df = pd.read_csv(f'{DATA_DIR}/지역별_평균_데이터셋.csv')
season_processed_df = pd.read_csv(f'{DATA_DIR}/계절별_평균_데이터셋.csv')
detailed_area_df = pd.read_csv(f'{DATA_DIR}/상세지역별_평균_데이터셋.csv')

# x축 순서 고정
season_processed_df['season'] = pd.Categorical(season_processed_df['season'],
                                               categories=['봄', '여름', '가을', '겨울'])
season_processed_df = season_processed_df.sort_values('season')

detailed_area_df['detailed_area'] = pd.Categorical(detailed_area_df['detailed_area'],
                                                   categories=['서울', '경기', '인천', '비수도권'])
detailed_area_df = detailed_area_df.sort_values('detailed_area')


def format_pollutant_label(pollutant):
    """'PM10(㎍/m3)' → 'PM10 (μg/m³)'"""
    unit = 'μg/m³' if 'PM' in pollutant else 'ppm'
    return f"{pollutant.split('(')[0]} ({unit})"


def create_dual_axis_plot(data, x_col, title, is_monthly=True, is_population_adjusted=False):
    """왼쪽 축에 대기오염물질(z-score), 오른쪽 축에 질환별 환자 수를 그린다."""
    fig, ax1 = plt.subplots(figsize=(15, 8))
    ax2 = ax1.twinx()
    ax1.grid(True, linestyle='--', alpha=0.7)

    pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)']
    colors = ['red', 'orange', 'green', 'skyblue', 'mediumpurple']
    for pollutant, color in zip(pollutants, colors):
        ax1.plot(data[x_col], data[pollutant], label=format_pollutant_label(pollutant),
                 color=color, marker='o', linestyle='-')

    diseases = ['J00', 'J30', 'J44', 'J45']
    disease_colors = ['magenta', 'blue', 'brown', 'black']
    suffix = '환자 수 (10만명당)' if is_population_adjusted else '환자 수'
    for disease, color in zip(diseases, disease_colors):
        ax2.plot(data[x_col], data[disease], label=f'{disease} {suffix}',
                 color=color, linestyle='--', marker='s')

    if is_monthly:
        plt.xticks(range(1, 13))
        ax1.set_xlim(0.5, 12.5)

    ax1.set_xlabel(x_col)
    ax1.set_ylabel('z-score 대기오염물질 수치')
    ax2.set_ylabel('인구 10만명당 환자 수' if is_population_adjusted else '환자 수 (명)')
    plt.title(title, pad=20, size=14)
    plt.xticks(rotation=45, ha='right' if not is_monthly else 'center')

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='center left', bbox_to_anchor=(1.15, 0.5))

    plt.tight_layout()
    return fig


# (데이터, x축 컬럼, 제목, 월별 여부, 인구 보정 여부, 저장 파일명)
plot_configs = [
    (monthly_processed_df, 'month', '2차 전처리 - 월별 정제된 대기오염물질과 환자 수 관계', True, False,
     '결과/2-2) 2단계 시각화_월별.png'),
    (area_processed_df, 'area', '2차 전처리 - 지역별 정제된 대기오염물질과 인구 10만명당 환자 수 관계', False, True,
     '결과/2-2) 2단계 시각화_지역별.png'),
    (season_processed_df, 'season', '2차 전처리 - 계절별 정제된 대기오염물질과 환자 수 관계', False, False,
     '결과/2-2) 2단계 추가 시각화_계절별.png'),
    (detailed_area_df, 'detailed_area', '2차 전처리 - 수도권/비수도권 정제된 대기오염물질과 인구 10만명당 환자 수 관계', False, True,
     '결과/2-2) 2단계 추가 시각화_수도권.png'),
]

for *config, output_path in plot_configs:
    fig = create_dual_axis_plot(*config)
    fig.savefig(output_path, dpi=300)

plt.show()
