import sys
import os

backend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../backend'))
project_root = os.path.dirname(backend_path)
if project_root not in sys.path:
    sys.path.insert(0, project_root)

import streamlit as st
from backend.main import transpile

st.title("🔥 C++ → Java AI Transpiler")

code = st.text_area("Paste your C++ code here:")

mode = st.radio("Mode", ["Rule-Based", "AI-Based"])

if st.button("Convert"):
    try:
        if mode == "AI-Based":
            result = transpile(code, use_ai=True)
        else:
            result = transpile(code, use_ai=False)
    except Exception as exc:
        st.error(str(exc))
        st.stop()

    st.subheader("Java Output:")
    st.code(result, language='java')