import streamlit as st

#タイトル表示
st.title("Streamlit　デモアプリ")
st.title("Streamlit　デモアプリ")
# テキストを表示
st.write("こんにちは！これは最初のステップです")
st.write("こんにちは！これは最初のステップです")
st.write(3 *2)

st.title("入力の取得")

# テキスト入力
name = st.text_input("お名前を教えてください")
num  = st.number_input("来所回数を教えてください")
# 数値入力（スライダー）
age = st.slider("年齢を選択", 0, 100, 25)

if name:
    st.write(f"{name}さん（{age}歳）、{num}回目のご来場、ようこそ！")

st.title("ボタンの利用")

if st.button("おみくじを引く"):
    # ボタンが押されたときだけ実行
    st.balloons() # お祝いのアニメーション
    st.success("大吉です！")

    st.title("選択UI")

# セレクトボックス
option = st.selectbox(
    "好きなフルーツは？",
    ["りんご", "バナナ", "メロン"]
)

# ラジオボタン
size = st.radio("サイズを選択", ["S", "M", "L"])

st.write(f"選んだのは: {option} の {size} サイズです。")

import pandas as pd

st.title("データの表示")

df = pd.DataFrame({
    '名前': ['田中', '佐藤', '鈴木'],
    '得点': [85, 92, 78]
})

# インタラクティブなテーブル
st.dataframe(df)
# 静的なテーブル
st.table(df)

import numpy as np
st.title("グラフの描画")

# ランダムなデータを生成
chart_data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)

# 折れ線グラフを表示
st.line_chart(chart_data)

import streamlit as st

# サイドバーにタイトル
st.sidebar.title("設定メニュー")

# サイドバーに入力項目を追加
user_id = st.sidebar.text_input("ID入力")
mode = st.sidebar.selectbox("モード", ["閲覧", "編集"])

st.write(f"メイン画面：現在のモードは {mode} です。")