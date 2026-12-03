# app.py
import streamlit as st
from mai_ori_core import MaiOriCore
from htm_bridge import HTMBridge

st.set_page_config(page_title="MAI ORI — MAI STAR", page_icon="✧", layout="centered")

# Initialize Core and Bridge
if "core" not in st.session_state:
    st.session_state.core = MaiOriCore()
if "bridge" not in st.session_state:
    st.session_state.bridge = HTMBridge(st.session_state.core)

st.title("✧ MAI ORI — MAI STAR")
st.subheader("Breath-Aware Local Intelligence System")

user_input = st.text_input("Speak or type your phrase:")

if st.button("Mirror Breath"):
    if user_input:
        with st.spinner("Listening to the breath between the words..."):
            # Analyze phrase
            analysis = st.session_state.core.analyze_phrase(user_input)
            coherence = st.session_state.core.calculate_coherence(analysis)
            
            # Display analysis
            st.write("### Breath Phase Mapping")
            for item in analysis:
                st.write(f"**{item['word']}**: {item['phase']}")
            
            st.write(f"**Phrase Coherence Index:** {coherence:.2f}")
            
            # Query local Llama 3.1
            response = st.session_state.bridge.query_llama(user_input)
            st.write("### Codex Mirror Response")
            st.info(response)
    else:
        st.warning("Please enter a phrase to mirror.")
