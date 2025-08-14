import os
import tempfile
import streamlit as st
from assistant import Config, LLM, Transcriber, TextToSpeech
from openai import OpenAI

# Sayfa ayarları
st.set_page_config(
    page_title="Sesli Asistan",
    page_icon="🎙️",
    layout="wide"
)

# Sidebar - Ayarlar
def sidebar():
    with st.sidebar:
        st.title("⚙️ Ayarlar")
        config = Config()
        
        # Model seçenekleri
        st.selectbox(
            "Ses Modeli",
            ["alloy", "echo", "fable", "onyx", "nova", "shimmer"],
            index=0,
            key="voice_model"
        )
        
        st.slider(
            "Yaratıcılık Seviyesi",
            0.0, 1.0, 0.7,
            key="temperature"
        )
        
        if st.button("Sohbet Geçmişini Temizle"):
            st.session_state.messages = []
        
        st.divider()
        st.info("""
        **Kullanım Kılavuzu:**
        1. Mikrofon butonuna basarak konuşun
        2. 'Enter' ile gönderin
        3. Asistan yanıt verecektir
        """)

# Ana uygulama
def main():
    # Session state başlatma
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Config yükle
    config = Config()
    client = OpenAI(api_key=config.openai_api_key)
    
    # Bileşenleri oluştur
    transcriber = Transcriber(client, config.whisper_model)
    tts = TextToSpeech(client, config.tts_model, st.session_state.get("voice_model", "alloy"))
    llm = LLM(config)
    
    # UI
    st.title("🏨 Otel Sesli Asistanı")
    st.caption("Sesli komutlarınızla otel hizmetlerini yönetin")
    
    # Sohbet geçmişi
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
            if message.get("audio"):
                st.audio(message["audio"])
    
    # Ses girişi
    audio_bytes = audio_recorder(
        "Konuşmak için tıklayın", 
        pause_threshold=2.0,
        key="recorder"
    )
    
    if audio_bytes:
        # Geçici dosyaya kaydet
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_bytes)
            audio_path = tmp_file.name
        
        # Transkripsiyon
        user_text = transcriber.transcribe_wav(audio_path)
        
        if user_text:
            # Kullanıcı mesajını göster
            st.session_state.messages.append({"role": "user", "content": user_text})
            with st.chat_message("user"):
                st.markdown(user_text)
                st.audio(audio_path)
            
            # Asistan yanıtı
            with st.chat_message("assistant"):
                with st.spinner("Düşünüyorum..."):
                    response_text = llm.ask(user_text)
                
                st.markdown(response_text)
                
                # Sesli yanıt oluştur
                with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as resp_file:
                    tts.synthesize(response_text, resp_file.name)
                    st.audio(resp_file.name)
                
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response_text,
                    "audio": resp_file.name
                })

# Uygulamayı çalıştır
if __name__ == "__main__":
    from audio_recorder_streamlit import audio_recorder
    sidebar()
    main()