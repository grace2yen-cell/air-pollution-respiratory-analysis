"""1차 전처리 결과(월별·지역별): 대기오염물질과 환자 수 관계."""
import pandas as pd
import matplotlib.pyplot as plt

plt.rc('font', family='Malgun Gothic')
plt.rcParams['axes.unicode_minus'] = False

monthly_df = pd.read_csv('../bigdataSet/baseData/연도월지역별데이터셋/3)최종데이터셋csv/월별_평균.csv')
area_df = pd.read_csv('../bigdataSet/baseData/연도월지역별데이터셋/3)최종데이터셋csv/지역별_평균.csv')


def format_pollutant_label(pollutant):
    """'PM10(㎍/m3)' → 'PM10 (μg/m³)'"""
    return f"{pollutant.split('(')[0]} ({'μg/m³' if 'PM' in pollutant else 'ppm'})"


def create_dual_axis_plot(data, x_col, title, is_monthly=True):
    """왼쪽 축에 대기오염물질, 오른쪽 축에 질환별 환자 수를 그린다."""
    fig, ax1 = plt.subplots(figsize=(15, 8))
    ax1.grid(True, linestyle='--', alpha=0.7)
    ax2 = ax1.twinx()

    pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)']
    colors = ['red', 'orange', 'green', 'skyblue', 'mediumpurple']
    for pollutant, color in zip(pollutants, colors):
        ax1.plot(data[x_col], data[pollutant], label=format_pollutant_label(pollutant),
                 color=color, marker='o', linestyle='-')

    diseases = ['J00(환자수)', 'J30(환자수)', 'J44(환자수)', 'J45(환자수)']
    disease_colors = ['magenta', 'blue', 'brown', 'black']
    for disease, color in zip(diseases, disease_colors):
        ax2.plot(data[x_col], data[disease], label=f"{disease.split('(')[0]} 환자 수",
                 color=color, linestyle='--', marker='s')

    if is_monthly:
        plt.xticks(range(1, 13))
        ax1.set_xlim(0.5, 12.5)

    ax1.set_xlabel(x_col)
    ax1.set_ylabel('대기오염물질 수치')
    ax2.set_ylabel('환자 수 (명)')
    plt.title(title, pad=20, size=14)
    plt.xticks(rotation=45, ha='right' if not is_monthly else 'center')

    lines1, labels1 = ax1.get_legend_handles_labels()
    lines2, labels2 = ax2.get_legend_handles_labels()
    ax1.legend(lines1 + lines2, labels1 + labels2, loc='center left', bbox_to_anchor=(1.15, 0.5))

    plt.tight_layout()
    return fig


monthly_fig = create_dual_axis_plot(monthly_df, 'month', '1차 전처리 - 월별 대기오염물질과 환자 수 관계')
monthly_fig.savefig('결과/2-1) 1단계 시각화_월별.png', dpi=300)

area_fig = create_dual_axis_plot(area_df, 'area', '1차 전처리 - 지역별 대기오염물질과 환자 수 관계', False)
area_fig.savefig('결과/2-1) 1단계 시각화_지역별.png', dpi=300)

plt.show()
