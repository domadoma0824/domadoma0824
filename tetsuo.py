import streamlit as st

st.title('初めてのstreamlit')
st.write('きのこ')
text=st.text_input('あなたの名前を教えてください')
st.write("あなたの名前は、"+ text + " です")
condition=st.slider("あなたの今の調子は？",0,100,50)
st.write("コンディション:",condition)
option=st.selectbox(
    "好きな数字を教えてください",
    list(["1番","2番","3番","4番"])
)
st.write("あなたが選択したのは,"+option+"です")
left_column,right_column=st.columns(2)
button=left_column.button("右カラムに文字を表示")
if button:
    right_column.write("ここは右カラムです")
from PIL import Image
img=Image.open("まおだいすき.jpg")
st.image(img,caption="生活場面")
import pandas as pd
import numpy as np
df=pd.DataFrame(np.random.rand(100,2)/[50,50]+[36.64,138.19],columns=["lat","lon"])
st.map(df)
st.table(df)
st.bar_chart(df)
