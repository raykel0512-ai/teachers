import streamlit as st
import pandas as pd

# 페이지 설정
st.set_page_config(page_title="선생님 복무 관리 시스템", layout="wide")

st.title("🏫 교사 복무 및 시간표 시각화 시스템")

# 1. 초기 데이터 설정 (업로드 기능 대신 우선 샘플 데이터 생성)
if 'teacher_data' not in st.session_state:
    teachers = ["김철수", "이영희", "박지민", "최현우", "정수정"]
    data = []
    for t in teachers:
        row = {"성명": t}
        for i in range(1, 8):
            row[f"{i}교시"] = "수업" # 기본값
        data.append(row)
    st.session_state.teacher_data = pd.DataFrame(data)

# 2. 사이드바 - 복무 입력
st.sidebar.header("복무 기록 입력")
selected_teacher = st.sidebar.selectbox("선생님 선택", st.session_state.teacher_data["성명"])
absence_type = st.sidebar.selectbox("사유", ["수업", "공결", "병결", "사결"])
periods = st.sidebar.multiselect("교시 선택", [f"{i}교시" for i in range(1, 8)])

if st.sidebar.button("적용하기"):
    for p in periods:
        st.session_state.teacher_data.loc[st.session_state.teacher_data["성명"] == selected_teacher, p] = absence_type
    st.success(f"{selected_teacher} 선생님 설정 완료")

# 3. 시각화 로직 (색상 지정)
def color_status(val):
    if val == "공결":
        color = '#D1E8FF'  # 파란색 계열
    elif val == "병결":
        color = '#FFD1D1'  # 빨간색 계열
    elif val == "사결":
        color = '#FFEBB7'  # 노란색 계열
    else:
        color = 'white'    # 일반 수업
    return f'background-color: {color}'

# 4. 메인 화면 시각화
st.subheader("📅 오늘자 교사 복무 현황")
styled_df = st.session_state.teacher_data.style.applymap(color_status, subset=[f"{i}교시" for i in range(1, 8)])

st.table(styled_df)

# 범례 표시
st.markdown("""
---
**범례:** 
<span style='background-color: #D1E8FF; padding: 2px 5px;'>공결</span>
<span style='background-color: #FFD1D1; padding: 2px 5px;'>병결</span>
<span style='background-color: #FFEBB7; padding: 2px 5px;'>사결</span>
<span>⬜ 일반(수업)</span>
""", unsafe_allow_html=True)

# 5. 명렬 업로드 기능 (CSV)
st.sidebar.markdown("---")
uploaded_file = st.sidebar.file_uploader("선생님 명렬 업로드(CSV)", type="csv")
if uploaded_file:
    new_df = pd.read_csv(uploaded_file)
    # 여기에 기존 양식으로 변환하는 로직 추가 가능
    st.sidebar.info("파일이 업로드되었습니다.")
