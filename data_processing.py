import pandas as pd 

import matplotlib.pyplot as plt
import seaborn as sns
import io

# 이상치를 제거하는 함수  
def remove_outliers(df):  
    for column in df.columns:  
        # 열이 숫자형 데이터를 포함하고 있는지 확인  
        if df[column].dtype == 'float64' or df[column].dtype == 'int64':  
            Q1 = df[column].quantile(0.25)  
            Q3 = df[column].quantile(0.75)  
            IQR = Q3 - Q1  

            # IQR에 기반한 이상치의 범위 정의  
            lower_bound = Q1 - 1.5 * IQR  
            upper_bound = Q3 + 1.5 * IQR  

            # 조건에 맞지 않는 (즉, 이상치인) 데이터 필터링  
            df = df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]  

    return df

def convert_temperature(df) :
    df['time_stamp'] = pd.to_datetime(df['time_stamp'])

    plot_data = df[['time_stamp', 'AmbientConditions.AmbientHumidity.U.Actual', 'AmbientConditions.AmbientTemperature.U.Actual']]

    return plot_data

df = pd.read_csv('./data/continuous_factory_process.csv')

buffer = io.StringIO()
df.info(buf=buffer)
s = buffer.getvalue()


df_std = df.std(numeric_only=True)
std0_columns = []

for idx, std in list(zip(df_std.index, df_std)):
    if std <= 0.001:
        std0_columns.append(idx)
    else:
        pass

df2 = df.drop(std0_columns, axis=1)

std0_columns2 = std0_columns.append("time_stamp")

df_corr = df2.drop("time_stamp", axis=1)
