import streamlit as st

st.write("Hello World!")
st.title("Streamlit")
st.header("Header")
st.text("Text")

st.button('click me')

agree = st.checkbox('i agree')

if agree :
   st.write('done')

level = st.slider('select one ',1,5)    

file = st.file_uploader('upload a file ' , type=['csv','txt'])