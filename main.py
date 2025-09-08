import streamlit as st

import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns
import io

import texts
import data_processing as dp

st.set_page_config(layout="wide")

st.write(texts.title_text)
st.divider()

st.write(texts.ch1_text)

col1, col2 = st.columns([0.3, 0.7], gap="small")

with col1 :
    data_check_methods = st.radio(
        "데이터 확인 방법",
        ["info", "Random", "Describe", "Full"],
        captions = ["데이터 개요를 확인할 수 있습니다.", "무작위 데이터 10개를 확인할 수 있습니다.", "데이터의 기술 통계량을 확인할 수 있습니다.","데이터 전체를 확인할 수 있습니다."]
    )

with col2 :
    if data_check_methods == "Full" :
        st.dataframe(dp.df)
    elif data_check_methods == "Random" : 
        st.dataframe(dp.df.sample(10))
    elif data_check_methods == "Describe" : 
        st.dataframe(dp.df.describe())
    else : 
        st.text(dp.s)
        st.write(texts.ch1_text2)

st.divider()


st.write(texts.ch2_text)

temp_df = dp.remove_outliers(dp.df)


time_col1, time_col2 = st.columns(2)

with time_col1 :
    fig, ax = plt.subplots(figsize=(10, 3))
    ax.plot(temp_df['time_stamp'], temp_df['AmbientConditions.AmbientHumidity.U.Actual'], color="blue")

    ax.set_title("AmbientConditions.AmbientHumidity.U.Actual")
    plt.xticks(temp_df['time_stamp'][::17], rotation=45)
    st.pyplot(fig)

    fig, ax = plt.subplots(figsize=(10, 3))
    ax.plot(temp_df['time_stamp'], temp_df['AmbientConditions.AmbientTemperature.U.Actual'], color="red")

    ax.set_title("AmbientConditions.AmbientTemperature.U.Actual")
    plt.xticks(temp_df['time_stamp'][::17], rotation=45)
    st.pyplot(fig)

with time_col2 :
    
    to_remove = ["time_stamp", "AmbientConditions.AmbientHumidity.U.Actual", "AmbientConditions.AmbientTemperature.U.Actual"]
    filtered_list = [x for x in list(dp.df.columns) if x not in to_remove]


    select_data = st.selectbox(
        "선 그래프로 보고싶은 데이터를 선택하세요",
        (filtered_list)
        
    )

    fig, ax = plt.subplots(figsize=(10, 7))
    ax.plot(temp_df['time_stamp'], temp_df[select_data], color="green")

    ax.set_title(select_data)
    plt.xticks(temp_df['time_stamp'][::17], rotation=45)
    st.pyplot(fig)

st.write(texts.ch2_text2)

col3, col4 = st.columns([0.3, 0.7], gap="small")

with col3 : 
    corr_check_methods = st.radio(
        "상관관계 확인 방법",
        ["Table", "Heatmap"],
        captions = ["표 형식으로 확인합니다.", "히트맵 그래프로 확인합니다."]
    )

    if corr_check_methods == "Table" :
        st.text_area("상관관계란?",
                     "두 변수 간의 관계의 강도와 방향을 수량화하는 통계적 방법입니다. 상관관계를 통해 한 변수의 변화가 다른 변수의 변화와 어떤 관계를 가지는지를 알 수 있으며, 이는 변수들 사이의 선형적 관계를 나타냅니다. 상관관계는 -1에서 +1 사이의 값을 가지며, 이를 상관 계수(Correlation Coefficient)라고 합니다.", 
                     height=200)
    else :    
        st.text_area("히트맵이란?", 
                     "데이터의 매트릭스를 색상의 변화를 통해 시각적으로 표현한 그래프입니다. 이는 데이터의 패턴, 변화, 밀도 등을 한눈에 파악하기 좋게 해주며, 특히 대규모 데이터 세트 내에서 복잡한 관계와 구조를 이해하는 데 유용합니다. 히트맵은 다양한 분야에서 사용되며, 특히 데이터 과학, 통계 분석, 기계 학습, 바이오인포매틱스 등에서 널리 적용됩니다.",
                     height=200)

with col4 : 
    if corr_check_methods == "Table" : 
        st.dataframe(dp.df_corr.corr())
    else :
        fig, ax = plt.subplots()
        cax = ax.pcolor(dp.df_corr.corr())  

        # colorbar 추가  
        fig.colorbar(cax)

        st.pyplot(fig)


st.write(texts.ch2_text3)

col5, col6 = st.columns(2)

with col5 : 

    variable = st.selectbox(
        "변수 선택",
        ("Stage2.Output.Measurement1.U.Actual", "Stage2.Output.Measurement2.U.Actual", "Stage2.Output.Measurement3.U.Actual", "Stage2.Output.Measurement4.U.Actual", "Stage2.Output.Measurement5.U.Actual",
         "Stage2.Output.Measurement6.U.Actual", "Stage2.Output.Measurement7.U.Actual", "Stage2.Output.Measurement8.U.Actual", "Stage2.Output.Measurement9.U.Actual", "Stage2.Output.Measurement10.U.Actual",
         "Stage2.Output.Measurement11.U.Actual", "Stage2.Output.Measurement12.U.Actual", "Stage2.Output.Measurement13.U.Actual", "Stage2.Output.Measurement14.U.Actual"),
    )

    bin = st.slider('histogram bins', 5, 40, 20, step=1)
    
    st.dataframe(dp.df[variable].describe(), width=700)
    

with col6 :
    agree = st.toggle("이상치 제거한 데이터 확인하기")
    
    if agree :
        clear_df = dp.remove_outliers(dp.df)

        fig, ax = plt.subplots(figsize=(9, 4))

        ax.set_xlabel(variable) 
        ax.set_ylabel('counts')

        ax.hist(clear_df[variable], bins=bin)
        st.pyplot(fig)


        fig, ax = plt.subplots(figsize=(6, 2))
        ax.set_ylabel(variable)

        ax.boxplot(clear_df[variable], vert=False)
        st.pyplot(fig)
    
    else :
        fig, ax = plt.subplots(figsize=(9, 4))

        ax.set_xlabel(variable) 
        ax.set_ylabel('counts')

        ax.hist(dp.df[variable], bins=bin)
        st.pyplot(fig)


        fig, ax = plt.subplots(figsize=(6, 2))
        ax.set_ylabel(variable)

        ax.boxplot(dp.df[variable], vert=False)
        st.pyplot(fig)


st.write(texts.ch2_text4)

col7, col8 = st.columns(2)

with col7 : 
    option = st.selectbox(
        'Machine 1, 2, 3 원재료 변수 시각화',
        ('Machine1', 'Machine2', 'Machine3')
    )

    selected_list = []
    color = None

    if option == 'Machine1':  
        selected_list = ['Machine1.RawMaterial.Property1','Machine1.RawMaterial.Property2', 'Machine1.RawMaterial.Property3', 'Machine1.RawMaterial.Property4']  
        color = "blue"
    elif option == 'Machine2':  
        selected_list = ['Machine2.RawMaterial.Property1','Machine2.RawMaterial.Property2', 'Machine2.RawMaterial.Property3', 'Machine2.RawMaterial.Property4']  
        color = "orange"
    elif option == 'Machine3':  
        selected_list = ['Machine3.RawMaterial.Property1','Machine3.RawMaterial.Property2', 'Machine3.RawMaterial.Property3', 'Machine3.RawMaterial.Property4']  
        color = "green"

    fig, ax = plt.subplots(2, 2)  

    # 선택된 리스트에 따라 히스토그램 생성  
    for i, variable in enumerate(selected_list):  
        dp.df.hist(column=variable, bins=30, ax=ax[i//2, i%2], color=color)  
        ax[i//2, i%2].set_title(variable) 

    fig.tight_layout()  
    st.pyplot(fig)


with col8 : 
    option2 = st.selectbox(
        'Machine 1, 2, 3 설비 변수 시각화',
        ('Machine1', 'Machine2', 'Machine3')
    )

    selected_machine_list = []

    if option2 == 'Machine1':  
        selected_machine_list = ['Machine1.Zone1Temperature.C.Actual','Machine1.Zone2Temperature.C.Actual', 'Machine1.MotorAmperage.U.Actual', 'Machine1.MotorRPM.C.Actual', 'Machine1.MaterialPressure.U.Actual', 'Machine1.MaterialTemperature.U.Actual','Machine1.ExitZoneTemperature.C.Actual']  
        color = "blue"
    elif option2 == 'Machine2':  
        selected_machine_list = ['Machine2.Zone1Temperature.C.Actual','Machine2.Zone2Temperature.C.Actual', 'Machine2.MotorAmperage.U.Actual', 'Machine2.MotorRPM.C.Actual', 'Machine2.MaterialPressure.U.Actual', 'Machine2.MaterialTemperature.U.Actual','Machine2.ExitZoneTemperature.C.Actual']  
        color = "orange"
    elif option2 == 'Machine3':  
        selected_machine_list = ['Machine3.Zone1Temperature.C.Actual','Machine3.Zone2Temperature.C.Actual', 'Machine3.MotorAmperage.U.Actual', 'Machine3.MotorRPM.C.Actual', 'Machine3.MaterialPressure.U.Actual', 'Machine3.MaterialTemperature.U.Actual','Machine3.ExitZoneTemperature.C.Actual']  
        color = "green"

    fig, ax = plt.subplots(4, 2)

    for i, variable in enumerate(selected_machine_list):
        dp.df.hist(column = variable, bins = 30,  ax=ax[i//2, i%2], color=color)
        ax[i//2, i%2].set_title(variable, fontsize=10)

    fig.tight_layout()

    st.pyplot(fig)







st.divider()

st.write(texts.ch3_text)


st.download_button(
    label="Download data as CSV",
    data=dp.df.to_csv(),
    file_name='data.csv',
    mime='csv',
)