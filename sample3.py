import streamlit as st

st.title("レイアウト分割")

# 2つのカラムを作成
col1, col2 = st.columns(2)

with col1:
    st.header("左側")
    st.write("ここには画像や説明を入れます。")

with col2:
    st.header("右側")
    st.button("右側のボタン")

    import streamlit as st
import pandas as pd

st.title("ファイルアップロード")

uploaded_file = st.file_uploader("CSVファイルを選択してください", type='csv')

if uploaded_file is not None:
    # アップロードされたファイルを読み込む
    df = pd.read_csv(uploaded_file)
    st.write("プレビュー:")
    st.dataframe(df.head())


st.title("カウンター（状態保持）")

# セッション状態を初期化
if 'count' not in st.session_state:
    st.session_state.count = 0

increment = st.button('カウントアップ')
if increment:
    st.session_state.count += 1

st.write(f"現在のカウント: {st.session_state.count}")