import streamlit as st


st.title("Hello World")
st.write("This is my first Streamlit app!")

st.header("This is a header")
st.subheader("This is a subheader")
st.markdown("This is some **markdown** text")
st.code("This is some code")
st.write("This is some text with a link to [Streamlit](https://streamlit.io/)")
st.write("This is some text with an emoji :smile:")
st.write("This is some text with a math equation: $E=mc^2$")


st.button("Click me!")
st.checkbox("Check me out!")
st.radio("Pick one:", ["Option 1", "Option 2"])
st.selectbox("Pick one:", ["Option 1", "Option 2"])
st.multiselect("Pick some:", ["Option 1", "Option 2", "Option 3"])
st.slider("Slide me:", 0, 100)
st.select_slider("Slide to select:", ["Option 1", "Option 2", "Option 3"])
st.text_input("Enter some text:")
st.number_input("Enter a number:")
st.date_input("Enter a date:")
st.time_input("Enter a time:")
st.file_uploader("Upload a file:")
st.color_picker("Pick a color:")
st.audio("https://www.soundhelix.com/examples/mp3/SoundHelix-Song-1.mp3")
st.video("https://www.youtube.com/watch?v=ysz5S6PUM-U")
st.image("https://streamlit.io/images/brand/streamlit-mark-color.png")

st.balloons()
st.snow()