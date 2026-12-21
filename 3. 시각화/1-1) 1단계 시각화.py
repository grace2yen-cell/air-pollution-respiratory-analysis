"""1차 전처리 결과(연도별): 대기오염물질 농도와 질환별 환자 수 추이."""
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib import rc
import matplotlib.font_manager as fm
from matplotlib.ticker import FormatStrFormatter

# 한글 폰트 (Windows 맑은 고딕)
font_path = "C:/Windows/Fonts/malgun.ttf"
rc('font', family=fm.FontProperties(fname=font_path).get_name())

df = pd.read_csv('../bigdataSet/baseData/연도별전체데이터셋/3)최종데이터셋csv/연도별_최종데이터셋.csv')
print(df)

diseases = ['J00(환자수)', 'J30(환자수)', 'J44(환자수)', 'J45(환자수)']
for col in diseases:
    df[col] = df[col].str.replace(',', '').astype(float)

fig, ax1 = plt.subplots(figsize=(12, 6))
ax2 = ax1.twinx()

# 왼쪽 축: 대기오염물질
pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)']
colors = ['red', 'orange', 'green', 'blue', 'purple']
for pollutant, color in zip(pollutants, colors):
    ax1.plot(df['year'], df[pollutant], marker='o', label=pollutant, color=color, alpha=0.7)

# 오른쪽 축: 질환별 환자 수
colors_diseases = ['brown', 'blue', 'gray', 'black']
for disease, color in zip(diseases, colors_diseases):
    ax2.plot(df['year'], df[disease], marker='s', label=disease, linestyle=':', color=color)

ax1.set_xlabel('연도')
ax1.set_ylabel('대기오염물질 농도')
ax2.set_ylabel('환자 수')
ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: format(int(x), ',')))
ax1.xaxis.set_major_formatter(FormatStrFormatter('%d'))
ax1.set_xticks([2015, 2016, 2017, 2018, 2019])

# 두 축의 범례를 하나로 합침
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='center left', bbox_to_anchor=(1.15, 0.5))

plt.title('1차 전처리 - 연도별 대기오염물질 농도와 질환별 환자 수 추이')
plt.tight_layout()
plt.savefig('결과/1-1) 1단계 시각화.png', dpi=300)
plt.show()

# 참고: J44는 다른 선과 잘 구분되지만, SO2·NO2·O3는 값이 비슷해 확대하지 않으면 잘 구분되지 않음
