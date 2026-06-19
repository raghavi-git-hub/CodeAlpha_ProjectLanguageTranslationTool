import streamlit as st
from deep_translator import GoogleTranslator
from gtts import gTTS
import os
import base64

# --- 1. Page Configuration ---
st.set_page_config(page_title="Language Translator", page_icon="🌍", layout="centered")

st.title("🌍 AI Language Translation Tool")
st.markdown("Translate text instantly across multiple languages.")

# --- 2. Get Supported Languages ---
# Fetching the dictionary of supported languages from deep-translator
langs_dict = GoogleTranslator().get_supported_languages(as_dict=True)
# Getting a list of language names to display in the dropdowns
language_names = list(langs_dict.keys())

# --- 3. User Interface (UI) Setup ---
# Creating two columns for the source and target language dropdowns
col1, col2 = st.columns(2)

with col1:
    source_lang = st.selectbox("Source Language", ["auto"] + language_names, index=0)

with col2:
    # Defaulting target language to Spanish as an example
    target_lang = st.selectbox("Target Language", language_names, index=language_names.index('spanish'))

# Text area for user input
text_to_translate = st.text_area("Enter text to translate:", height=150)

# --- 4. Translation Logic ---
if st.button("Translate", type="primary"):
    if not text_to_translate.strip():
        st.warning("Please enter some text to translate.")
    else:
        with st.spinner("Translating..."):
            try:
                # Map the selected language names to their language codes
                source_code = 'auto' if source_lang == 'auto' else langs_dict[source_lang]
                target_code = langs_dict[target_lang]

                # Initialize the translator and process the text
                translator = GoogleTranslator(source=source_code, target=target_code)
                translated_text = translator.translate(text_to_translate)

                # Display the result
                st.success("Translation Complete!")
                st.subheader("Translated Text:")
                st.info(translated_text)

                # --- 5. Optional Feature: Text-to-Speech ---
                # Generate audio of the translated text
                tts = gTTS(text=translated_text, lang=target_code, slow=False)
                tts.save("output.mp3")
                
                # Display the audio player in the UI
                st.audio("output.mp3", format="audio/mp3")

            except Exception as e:
                st.error(f"An error occurred: {e}")

# --- 6. Cleanup ---
# Remove the audio file after it's loaded to save space
if os.path.exists("output.mp3"):
    os.remove("output.mp3")