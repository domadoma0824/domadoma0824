
import streamlit as st

st.set_page_config(page_title="ランニング計算アプリ", page_icon="🏃")

st.title("🏃 ランニング計算アプリ")
st.write("走行距離とタイムから、ペースや平均速度を計算します。")

st.subheader("① 走行データを入力")

distance = st.number_input(
    "走行距離（km）",
    min_value=0.01,
    value=5.0,
    step=0.1
)

col1, col2, col3 = st.columns(3)

with col1:
    hours = st.number_input("時間", min_value=0, value=0)

with col2:
    minutes = st.number_input("分", min_value=0, max_value=59, value=25)

with col3:
    seconds = st.number_input("秒", min_value=0, max_value=59, value=0)

if st.button("計算する", type="primary"):

    total_seconds = hours * 3600 + minutes * 60 + seconds

    if total_seconds == 0:
        st.error("走行時間を入力してください。")

    else:
        pace = total_seconds / distance
        speed = distance / (total_seconds / 3600)

        pace_minutes = int(pace // 60)
        pace_seconds = int(round(pace % 60))

        if pace_seconds == 60:
            pace_minutes += 1
            pace_seconds = 0

        st.subheader("② 計算結果")

        result1, result2 = st.columns(2)

        with result1:
            st.metric(
                "1kmあたりのペース",
                f"{pace_minutes}:{pace_seconds:02d} /km"
            )

        with result2:
            st.metric(
                "平均速度",
                f"{speed:.2f} km/h"
            )

        st.subheader("③ 同じペースで走った場合の予想タイム")

        distances = {
            "5km": 5,
            "10km": 10,
            "ハーフマラソン": 21.0975,
            "フルマラソン": 42.195
        }

        for name, km in distances.items():
            predicted = round(pace * km)

            h = predicted // 3600
            m = (predicted % 3600) // 60
            s = predicted % 60

            st.write(f"**{name}：{h}時間{m}分{s}秒**")

        st.caption("※予想タイムは入力したペースを一定に保った場合の単純計算です。")
