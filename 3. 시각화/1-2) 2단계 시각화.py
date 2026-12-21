"""2차 전처리 결과(연도별): 표준화된 대기오염 농도와 총 환자 수."""
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib import rc
import matplotlib.font_manager as fm
import matplotlib as mpl
from matplotlib.ticker import FuncFormatter

# 한글 폰트 (Windows 맑은 고딕)
font_path = "C:/Windows/Fonts/malgun.ttf"
rc('font', family=fm.FontProperties(fname=font_path).get_name())
mpl.rcParams['axes.unicode_minus'] = False

merged_dataset = pd.read_csv('../bigdataSet/baseData2/1)연도별데이터셋/연도별_전체_데이터셋.csv')
x_col = 'year'

fig, ax1 = plt.subplots(figsize=(12, 6))

# 왼쪽 축: 대기오염물질 (z-score)
colors = ['red', 'orange', 'green', 'skyblue', 'mediumpurple']
pollutants = ['PM10(㎍/m3)', 'PM2.5(㎍/m3)', 'SO2(ppm)', 'NO2(ppm)', 'O3(ppm)']
for pollutant, color in zip(pollutants, colors):
    ax1.plot(merged_dataset[x_col], merged_dataset[pollutant], label=pollutant,
             color=color, marker='o', linestyle='-')

ax1.set_xlabel('연도')
ax1.set_ylabel('z-score 대기오염농도')
ax1.grid(axis='x', linestyle='--', alpha=0.5)

# 오른쪽 축: 총 환자 수
ax2 = ax1.twinx()
ax2.ticklabel_format(style='plain')
ax2.yaxis.set_major_formatter(FuncFormatter(lambda x, pos: f'{x:,.0f}'))
ax2.plot(merged_dataset[x_col], merged_dataset['totalPatient'], label='totalPatient',
         color='black', linestyle='--', marker='s')
ax2.set_ylabel('환자수')

lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc='center left', bbox_to_anchor=(1.15, 0.5))

ax1.set_xticks([2015, 2016, 2017, 2018, 2019])
plt.title('2단계 연도별 데이터 전처리 시각화')
plt.tight_layout()
plt.savefig('결과/1-2) 2단계 시각화.png', dpi=300)
plt.show()
