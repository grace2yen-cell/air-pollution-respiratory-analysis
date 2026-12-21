"""연도별 대기오염물질이 총 호흡기질환 환자 수에 미치는 영향 (상관분석 + 표준화 회귀)."""
import pandas as pd
import statsmodels.api as sm
import matplotlib.pyplot as plt
import matplotlib

matplotlib.rc('font', family='Malgun Gothic')
matplotlib.rc('axes', unicode_minus=False)

df = pd.read_csv('../bigdataSet/baseData2/1)연도별데이터셋/연도별_전체_데이터셋.csv')

pollution_columns = ['SO2(ppm)', 'NO2(ppm)', 'O3(ppm)', 'CO(ppm)', 'PM10(㎍/m3)', 'PM2.5(㎍/m3)']

missing_columns = [col for col in pollution_columns if col not in df.columns]
if missing_columns:
    raise KeyError(f"다음 컬럼이 데이터에 존재하지 않습니다: {missing_columns}")

# 평균 대기오염 농도와 총 환자 수의 피어슨 상관계수
df['pollution_average'] = df[pollution_columns].mean(axis=1)
correlation = df['pollution_average'].corr(df['totalPatient'])
print(f"평균 대기오염농도와 총 환자 수의 피어슨 상관계수: {correlation:.4f}")

X = df[pollution_columns]
y = df['totalPatient']

# 분산이 0인 컬럼(예: CO)은 회귀에서 제외
zero_variance_columns = X.loc[:, X.std() == 0].columns
if not zero_variance_columns.empty:
    X = X.drop(columns=zero_variance_columns)

# 표준화 회귀: X, y 모두 표준화하므로 상수항 없이 적합
std_X = (X - X.mean()) / X.std()
std_y = (y - y.mean()) / y.std()
std_model = sm.OLS(std_y, std_X).fit()

coefficients = std_model.params
if 'CO(ppm)' not in coefficients.index:
    coefficients['CO(ppm)'] = 0
coefficients = coefficients.sort_index()

plt.figure(figsize=(10, 6))
coefficients.plot(kind='bar', color='skyblue', edgecolor='black')
plt.axhline(0, color='black', linewidth=0.8, linestyle='--')
plt.title('대기오염 물질이 호흡기 질환에 미치는 영향 (표준화 회귀 계수)', fontsize=14)
plt.xlabel('대기오염 물질', fontsize=12)
plt.ylabel('표준화 회귀 계수', fontsize=12)
plt.xticks(range(len(coefficients)), coefficients.index, rotation=45, fontsize=10)
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.tight_layout()

plt.savefig('결과/1) 대기오염과 호흡기질환의 회귀막대그래프.png', dpi=300)
plt.show()
