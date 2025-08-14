import streamlit as st
from typing import List, Dict

def display_chat_history(messages: List[Dict]):
    """Sohbet geçmişini görüntüle"""
    for msg in messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])
            
            if msg.get("audio"):
                st.audio(msg["audio"])