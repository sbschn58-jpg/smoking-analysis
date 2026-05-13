import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import os

# 페이지 설정
st.set_page_config(page_title="서초구 흡연 데이터 분석", layout="wide")

# 1. DB 존재 여부 체크
DB_PATH = 'smoking.db'
if not os.path.exists(DB_PATH):
    st.error("🚨 데이터베이스 파일(smoking.db)을 찾을 수 없습니다! create_db.py를 먼저 실행해주세요.")
    st.stop()

# DB 연결 함수
def get_query_result(query):
    with sqlite3.connect(DB_PATH) as conn:
        return pd.read_sql(query, conn)

st.title("🚭 서초구 흡연 단속 및 시설 현황 대시보드")
st.markdown("---")

# --- 차트 1: 연도별 단속·시설 추이 ---
st.header("1. 연도별 단속 및 시설 추이")
sql1 = "SELECT 년도, 단속건수, 설치현황 FROM 흡연단속 ORDER BY 년도"
df1 = get_query_result(sql1)

col1_1, col1_2 = st.columns([2, 1])
with col1_1:
    # 라인 차트 시각화
    st.line_chart(df1.set_index('년도'))
with col1_2:
    st.code(sql1, language='sql')
    st.info("💡 **인사이트**\n- 연도별 단속 건수와 시설 설치 현황의 상관관계를 확인할 수 있습니다.\n- 시설이 늘어남에 따라 단속 건수가 줄어드는지 추이를 분석하기 용이합니다.")

st.markdown("---")

# --- 차트 2: 권역별 적발건수 ---
st.header("2. 권역별 총 적발건수 (합계)")
sql2 = """
SELECT 권역명, SUM(적발건수) as 총적발건수 
FROM 흡연단속건수 
GROUP BY 권역명 
ORDER BY 총적발건수 DESC
"""
df2 = get_query_result(sql2)

col2_1, col2_2 = st.columns([2, 1])
with col2_1:
    # 가로 막대 차트
    fig2 = px.bar(df2, x='총적발건수', y='권역명', orientation='h', 
                  color='총적발건수', color_continuous_scale='Reds')
    st.plotly_chart(fig2, use_container_width=True)
with col2_2:
    st.code(sql2, language='sql')
    st.info("💡 **인사이트**\n- 특정 권역에 단속이 집중되어 있음을 시각적으로 파악할 수 있습니다.\n- 단속이 빈번한 권역에 대한 추가 금연 캠페인이 필요할 수 있습니다.")

st.markdown("---")

# --- 차트 3: 흡연시설 형태별 분포 ---
st.header("3. 흡연시설 형태별 분포")
sql3 = """
SELECT 시설형태, COUNT(*) as 개수 
FROM 흡연시설 
GROUP BY 시설형태 
ORDER BY 개수 DESC
"""
df3 = get_query_result(sql3)

col3_1, col3_2 = st.columns([2, 1])
with col3_1:
    # 막대 차트
    fig3 = px.bar(df3, x='시설형태', y='개수', color='시설형태')
    st.plotly_chart(fig3, use_container_width=True)
with col3_2:
    st.code(sql3, language='sql')
    st.info("💡 **인사이트**\n- 서초구 내 어떤 형태의 흡연 시설이 가장 많이 설치되어 있는지 보여줍니다.\n- 시설 형태에 따른 관리 효율성을 검토할 기초 자료가 됩니다.")