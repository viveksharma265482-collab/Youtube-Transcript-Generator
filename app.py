import streamlit as st
from youtube_transcript_api import YouTubeTranscriptApi
from deep_translator import GoogleTranslator
import time

st.set_page_config(page_title="YouTube Transcript Generator", layout="centered")

st.title("🎥 YouTube Transcript Generator (All-India Edition)")

video_url = st.text_input("Yahan apna YouTube Video URL paste karein:")

if 'transcript' not in st.session_state:
    st.session_state.transcript = ""

if video_url:
    video_id = None
    if "v=" in video_url:
        video_id = video_url.split("v=")[1].split("&")[0]
    elif "youtu.be/" in video_url:
        video_id = video_url.split("youtu.be/")[1].split("?")[0]
        
    if video_id:
        st.video(video_url)
        
        if st.button("Generate Transcript"):
            try:
                with st.spinner("Transcript nikaal raha hoon..."):
                    # Using the required 1.2.4 API so you don't get the 'get_transcript' error
                    transcript_list = YouTubeTranscriptApi().list(video_id)
                    transcript = next(iter(transcript_list))
                    transcript_data = transcript.fetch()
                    st.session_state.transcript = " ".join([item.text for item in transcript_data])
            except Exception as e:
                st.error(f"Could not fetch transcript. Error details: {e}")

if st.session_state.transcript:
    st.success("🎉 Original Transcript taiyar hai!")
    st.text_area("Full Transcript:", st.session_state.transcript, height=200)
    
    st.download_button(
        label="Download Original Transcript 📥",
        data=st.session_state.transcript,
        file_name="original_transcript.txt",
        mime="text/plain"
    )
    
    st.markdown("---")
    st.header("🌐 Translate to Indian Languages")
    
    # Dictionary for major Indian languages mapping
    indian_languages = {
        "Hindi (हिन्दी) - North/Central India": "hi",
        "English - Official/Pan-India": "en",
        "Bengali (বাংলা) - West Bengal/Tripura": "bn",
        "Telugu (తెలుగు) - Andhra Pradesh/Telangana": "te",
        "Marathi (मराठी) - Maharashtra": "mr",
        "Tamil (தமிழ்) - Tamil Nadu/Puducherry": "ta",
        "Urdu (اُردُو) - Jammu & Kashmir/Telangana/UP": "ur",
        "Gujarati (ગુજરાતી) - Gujarat": "gu",
        "Kannada (ಕನ್ನಡ) - Karnataka": "kn",
        "Malayalam (മലയാളം) - Kerala/Lakshadweep": "ml",
        "Punjabi (ਪੰਜਾਬੀ) - Punjab/Delhi": "pa",
        "Odia (ଓଡ଼ିଆ) - Odisha": "or",
        "Assamese (অসমীয়া) - Assam": "as",
        "Maithili (মৈথিলী) - Bihar": "mai",
        "Sanskrit (संस्कृतम्) - Uttarakhand": "sa",
        "Santali (সাঁতালী) - Jharkhand/Odisha": "sat",
        "Sindhi (সিন্ধী) - Sindhi Community": "sd",
        "Konkani (कोंकणी) - Goa": "gom",
        "Dogri (डोगरी) - Jammu & Kashmir": "doi",
        "Manipuri (मणিপুরী) - Manipur": "mni",
        "Kashmiri (कश्मीरी) - Jammu & Kashmir": "ks",
        "Nepali (नेपाली) - Sikkim/West Bengal": "ne",
        "Bodo (बर') - Assam": "brx"
    }
    
    selected_lang_name = st.selectbox("Apni pasand ki bhasha chunein (Select Language):", list(indian_languages.keys()))
    
    if st.button("Translate Transcript"):
        try:
            with st.spinner(f"{selected_lang_name} mein translate ho raha hai..."):
                # Detect target language code
                tgt_code = indian_languages[selected_lang_name]
                
                # In this all-language mode, we use 'auto' for source detection
                text_to_translate = st.session_state.transcript
                chunks = [text_to_translate[i:i+1500] for i in range(0, len(text_to_translate), 1500)]
                
                translated_chunks = []
                for chunk in chunks:
                    try:
                        translated_part = GoogleTranslator(source="auto", target=tgt_code).translate(chunk)
                        translated_chunks.append(translated_part)
                        time.sleep(0.4)  # Safe anti-block delay
                    except:
                        translated_chunks.append("[Section Translation Error]")
                
                final_translation = " ".join(translated_chunks)
                
                st.success(f"🎉 {selected_lang_name} Translation Successful!")
                st.text_area(f"Translated Transcript ({selected_lang_name}):", final_translation, height=200)
                
                st.download_button(
                    label=f"Download {selected_lang_name} Transcript 📥",
                    data=final_translation,
                    file_name=f"translated_{selected_lang_name}.txt",
                    mime="text/plain"
                )
        except Exception as e:
            st.error(f"Translation failed. Error details: {e}")
