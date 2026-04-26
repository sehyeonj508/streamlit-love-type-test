import streamlit as st
import json
import time

st.title("연애 유형 테스트 👩‍❤️‍👨")

st.write("학번: 202440489")
st.write("이름: 정세현")

st.divider()

if "login" not in st.session_state:
    st.session_state.login = False

st.subheader("로그인")

user_id = st.text_input("아이디")
user_pw = st.text_input("비밀번호", type="password")

if st.button("로그인"):
    if user_id == "sehyun" and user_pw == "1220":
        st.session_state.login = True
        st.success("로그인 성공")
    else:
        st.error("아이디 또는 비밀번호가 틀렸습니다.")

# 캐싱
@st.cache_data
def load_quiz():
    time.sleep(1)
    with open("quiz_data.json", "r", encoding="utf-8") as file:
        return json.load(file)

if st.session_state.login:

    st.divider()
    st.subheader("당신의 연애 유형은?")

    quiz_list = load_quiz()

    score = {
        "secure": 0,
        "anxious": 0,
        "avoidant": 0
    }

    answers = []

    for i, quiz in enumerate(quiz_list):
        choice = st.radio(
            f"{i+1}. {quiz['question']}",
            quiz["options"],
            index=None,
            key=i
        )
        answers.append((choice, quiz))

    if st.button("결과 보기"):

        if None in [answer[0] for answer in answers]:
            st.warning("모든 문항에 답변해주세요!")

        else:
            for choice, quiz in answers:
                index = quiz["options"].index(choice)
                result_type = quiz["type"][index]
                score[result_type] += 1

            result = max(score, key=score.get)

            st.success("결과 분석 완료!")

            if result == "secure":
                st.write("💞안정형💞")
                st.write("편안하고 건강한 연애를 하는 유형")
            elif result == "anxious":
                st.write("❤️‍🩹불안형❤️‍🩹")
                st.write("상대의 애정을 많이 확인하고 싶어하는 유형")
            else:
                st.write("💔회피형💔")
                st.write("감정적 거리와 독립성을 중요하게 생각하는 유형")