import google.generativeai as genai
import streamlit as st
import os
from PIL import Image
from dotenv import load_dotenv


load_dotenv()

gemini_api_key =os.getenv("GEMINI_API_KEY")

genai.configure(api_key=gemini_api_key)

st.header("Image Anlyser")

uploaded_file = st.file_uploader("Upload An Image  :",type = ["png","jpg","jpeg"])
if uploaded_file is not None:
    st.image(Image.open(uploaded_file))

prompt = st.text_input("Enter The Text : ")

if st.button("Get Response "):
    img = Image.open(uploaded_file)
    model = genai.GenerativeModel("models/gemini-2.5-flash")

    response = model.generate_content([prompt,img])
    st.markdown(response.text)



a = 10
b =20
s = a+b

print(s)