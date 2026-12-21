"""계절별 대기오염물질과 호흡기질환의 상관관계 (계절별 히트맵 + 평균 상관계수)."""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('../bigdataSet/baseData2/2)월지역별데이터셋/월별_평균_데이터셋.csv')

season_map = {
    12: '겨울', 1: '겨울', 2: '겨울',
    3: '봄', 4: '봄', 5: '봄',
    6: '여름', 7: '여름', 8: '여름',
    9: '가을', 10: '가을', 11: '가을'
}
df['season'] = df['month'].map(season_map)

pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)', 'CO(ppm)']
diseases = ['J00', 'J30', 'J44', 'J45']
pollutant_labels = ['PM10\n(μg/m³)', 'PM2.5\n(μg/m³)', 'SO₂\n(ppm)', 'NO₂\n(ppm)', 'O₃\n(ppm)', 'CO\n(ppm)']
disease_labels = ['(J00)', '(J30)', '(J44)', '(J45)']
seasons_order = ['봄', '여름', '가을', '겨울']
season_color_map = {'봄': 'YlGn', '여름': 'coolwarm', '가을': 'YlOrBr', '겨울': 'Blues'}

# 계절별 오염물질 × 질환 상관계수 행렬 (계절당 3개월 데이터)
correlation_by_season = {}
for season in seasons_order:
    season_data = df[df['season'] == season]
    corr_matrix = np.zeros((len(pollutants), len(diseases)))
    for i, pollutant in enumerate(pollutants):
        for j, disease in enumerate(diseases):
            corr_matrix[i, j] = season_data[pollutant].corr(season_data[disease])
    correlation_by_season[season] = pd.DataFrame(corr_matrix, index=pollutant_labels, columns=disease_labels)

for season in seasons_order:
    plt.figure(figsize=(10, 8))
    plt.title(f'{season}의 대기오염물질과 호흡기질환 간의 상관관계', pad=20, fontsize=12)
    sns.heatmap(correlation_by_season[season], annot=True, cmap=season_color_map[season],
                linewidths=0.01, vmin=-1, vmax=1, fmt='.2f', cbar_kws={'label': '상관계수'})
    plt.xticks(rotation=45, ha='center')
    plt.tight_layout()
    plt.savefig(f'결과/3-1) 계절_{season}.png', dpi=300, bbox_inches='tight')
plt.show()

# 계절별 상관계수 절대값의 평균
season_avg_correlation = {season: np.abs(corr_df.values).mean()
                          for season, corr_df in correlation_by_season.items()}
correlations = [season_avg_correlation[season] for season in seasons_order]

plt.figure(figsize=(12, 6))
x = np.arange(len(seasons_order))
plt.bar(x, correlations, alpha=0.3, color='lightblue', width=0.4)
plt.plot(x, correlations, marker='o', linestyle='-', linewidth=2, markersize=10, color='darkblue')
plt.title('계절별 대기오염물질과 호흡기질환 간 평균 상관계수')
plt.xlabel('계절')
plt.ylabel('평균 상관계수 (절대값)')
plt.xticks(x, seasons_order)
plt.grid(True, axis='y', linestyle='--', alpha=0.7)

for i, v in enumerate(correlations):
    plt.text(i, v, f'{v:.3f}', ha='center', va='bottom')

plt.tight_layout()
plt.savefig('결과/3-1) 환경_계절별_평균.png', dpi=300, bbox_inches='tight')
plt.show()
