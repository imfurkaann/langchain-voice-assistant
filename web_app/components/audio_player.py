import streamlit as st
from typing import Optional

def audio_player(audio_path: str, autoplay: bool = True):
    """Özelleştirilmiş ses çalıcı bileşeni"""
    audio_html = f"""
    <audio controls {'autoplay' if autoplay else ''}>
        <source src="{audio_path}" type="audio/mpeg">
        Tarayıcınız audio elementini desteklemiyor.
    </audio>
    """
    st.components.v1.html(audio_html, height=50)