import streamlit as st
import requests

st.set_page_config(page_title="狗狗图片生成器", page_icon="🐕")

st.title("🐕 随机狗狗图片生成器")
st.write("点击按钮获取可爱的狗狗图片！")

col1, col2, col3 = st.columns([1, 2, 1])

with col2:
    if st.button("🎲 给我一只狗狗！", use_container_width=True):
        with st.spinner("正在召唤狗狗..."):
            url = "https://dog.ceo/api/breeds/image/random"
            response = requests.get(url)
            数据 = response.json()
            
            if 数据["status"] == "success":
                st.image(数据["message"], width=500)
                st.success("🎉 狗狗已送达！")
            else:
                st.error("😢 狗狗跑丢了...")

st.markdown("---")
st.caption("Made with ❤️ | API: Dog CEO")
