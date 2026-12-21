"""연도별 대기오염물질과 질환별 환자 수의 상관관계 히트맵."""
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Malgun Gothic'
plt.rcParams['axes.unicode_minus'] = False

df = pd.read_csv('../bigdataSet/baseData2/1)연도별데이터셋/연도별_전체_데이터셋.csv')

pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)']
diseases = ['J00', 'J30', 'J44', 'J45']

# 오염물질(행) × 질환(열) 부분만 사용
corr_subset = df[pollutants + diseases].corr().loc[pollutants, diseases]

plt.figure(figsize=(12, 8))
sns.heatmap(corr_subset, annot=True, fmt='.2f', cmap='coolwarm',
            linewidths=0.01, vmin=-1, vmax=1, annot_kws={"size": 15})
plt.title('대기오염물질과 호흡기질환 간의 상관관계', pad=20)
plt.tight_layout()

plt.savefig('결과/2) 대기오염과 호흡기질환 간의 상관관계.png', dpi=300)
plt.show()
