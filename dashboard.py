import tempfile
from pathlib import Path
import streamlit as st
import cv2
import numpy as np
from src.app import run
st.set_page_config(page_title="Smart Glasses Profile Analyser")
st.title("Smart Glasses Profile Analyser")
st.caption("Face detection and explicit profile selection; no biometric identification.")
pic=st.camera_input("Capture a consented image") or st.file_uploader("Upload image",type=["jpg","jpeg","png"])
sid=st.selectbox("Select demonstration profile",["DEMO001","DEMO002"])
if pic:
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp)/"input.jpg"
        p.write_bytes(pic.getvalue())
        try:
            result=run(p,Path(__file__).parent/"data/demo_profiles.csv",sid,tmp)
            st.image(str(Path(tmp)/"detected_faces.jpg"),caption="Actual detector output")
            st.metric("Face regions",result["faces_detected"])
            st.json(result)
        except (ValueError,OSError,cv2.error) as exc:
            st.error(str(exc))
