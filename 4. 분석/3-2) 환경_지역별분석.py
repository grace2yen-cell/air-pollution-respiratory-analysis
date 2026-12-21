"""지역별 대기오염물질과 호흡기질환의 상관관계 (지역별 평균 상관계수 + 수도권 히트맵)."""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('../bigdataSet/baseData2/2)월지역별데이터셋/월지역별_전체_데이터셋.csv')

pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)', 'CO(ppm)']
pollutant_labels = ['PM10\n(μg/m³)', 'PM2.5\n(μg/m³)', 'SO₂\n(ppm)', 'NO₂\n(ppm)', 'O₃\n(ppm)', 'CO\n(ppm)']
diseases = ['J00', 'J30', 'J44', 'J45']
disease_labels = ['(J00)', '(J30)', '(J44)', '(J45)']
metro_areas = ['경기', '서울', '인천']

# 지역별로 (오염물질 × 질환) 상관계수 24개의 평균
region_correlations = {}
for area in df['area'].unique():
    area_data = df[df['area'] == area]
    correlations = [area_data[p].corr(area_data[d]) for p in pollutants for d in diseases]
    region_correlations[area] = np.mean(correlations)

sorted_regions = sorted(region_correlations.items(), key=lambda x: x[1], reverse=True)
regions, correlations = zip(*sorted_regions)
x = np.arange(len(regions))

plt.figure(figsize=(12, 6))
plt.bar(x, correlations, alpha=0.3, color='lightblue', width=0.5)
plt.plot(x, correlations, marker='o', linestyle='-', linewidth=2, markersize=10, color='darkblue')
plt.title('지역별 대기오염물질과 호흡기질환 간 평균 상관계수')
plt.xlabel('지역')
plt.ylabel('평균 상관계수')
plt.ylim(0, max(correlations) * 1.1)
plt.xticks(x, regions)

for i, v in enumerate(correlations):
    plt.text(i, v, f'{v:.3f}', ha='center', va='bottom')

plt.grid(True, axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()
plt.savefig('결과/3-2) 환경_지역별_평균.png', dpi=300, bbox_inches='tight')
plt.show()

# 수도권 지역별 히트맵
for area in metro_areas:
    plt.figure(figsize=(10, 8))
    area_data = df[df['area'] == area]

    corr_matrix = pd.DataFrame(
        [[area_data[p].corr(area_data[d]) for d in diseases] for p in pollutants],
        index=pollutant_labels,
        columns=disease_labels
    )

    sns.heatmap(corr_matrix, annot=True, cmap='RdBu_r', linewidths=0.01,
                center=0, vmin=-1, vmax=1)
    plt.title(f"{area}의 호흡기질환과 대기오염물질 간의 상관관계")
    plt.xlabel('호흡기질환')
    plt.ylabel('대기오염물질')
    plt.tight_layout()
    plt.savefig(f'결과/3-2) 수도권_{area}.png', dpi=300, bbox_inches='tight')
    plt.show()
