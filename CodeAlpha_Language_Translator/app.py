import streamlit as st
from deep_translator import GoogleTranslator

st.set_page_config(page_title="Language Translation Tool")

st.title("🌐 Language Translation Tool")
st.write("Translate text between multiple languages")

languages = {
    "English": "en",
    "Telugu": "te",
    "Hindi": "hi",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es",
    "German": "de"
}

text = st.text_area("Enter Text")

source = st.selectbox(
    "Select Source Language",
    list(languages.keys())
)

target = st.selectbox(
    "Select Target Language",
    list(languages.keys())
)

if st.button("Translate"):
    if text:
        translated = GoogleTranslator(
            source=languages[source],
            target=languages[target]
        ).translate(text)

        st.success("Translated Text")
        st.write(translated)
    else:
        st.warning("Please enter some text")