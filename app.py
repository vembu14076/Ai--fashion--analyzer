import streamlit as st
from rembg import remove
from PIL import Image
import io
import numpy as np

# --- PAGE CONFIGURATION (Frontend Design) ---
st.set_page_config(page_title="AI Fashion Studio", layout="wide", initial_sidebar_state="expanded")

# Custom CSS for better look
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #ff4b4b; color: white; }
    .stDownloadButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #00cc66; color: white; }
    </style>
    """, unsafe_allow_html=True)

# --- SIDEBAR (Project Details) ---
with st.sidebar:
    st.title("⚙️ Settings")
    st.info("This AI uses the **U-2-Net** model to analyze fashion products.")
    st.write("**Project:** AI Fashion Analyzer")
    st.write("**Tech:** Python, Streamlit, Rembg")
    st.divider()
    st.write("Created for: College Project Demo")

# --- MAIN INTERFACE (Frontend) ---
st.title("👗 AI-Powered Smart Fashion Analyzer")
st.write("Professional Background Removal & Product Analysis for E-Commerce")

uploaded_file = st.file_uploader("Upload a product photo (SRK, T-shirt, Shoes, etc.)", type=["jpg", "jpeg", "png"])

if uploaded_file:
    # --- IMAGE PRE-PROCESSING ---
    input_image = Image.open(uploaded_file)
    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📸 Original Product")
        st.image(input_image, use_container_width=True)

    # --- BACKEND LOGIC (AI Processing) ---
    with col2:
        st.subheader("✨ AI Enhanced Result")
        with st.spinner("Analyzing pixels... Please wait..."):
            # The AI Magic happens here
            # Rembg automatically downloads U-2-Net model on first run
            output_image = remove(input_image)
            st.image(output_image,width="stretch")

    # --- FOOTER & DOWNLOAD ---
    st.divider()
    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        # Convert to Bytes for Download
        buf = io.BytesIO()
        output_image.save(buf, format="PNG")
        byte_im = buf.getvalue()
        
        st.download_button(
            label="📩 Download Professional PNG",
            data=byte_im,
            file_name="ai_fashion_output.png",
            mime="image/png"
        )

else:
    st.warning("Please upload an image to start the AI analysis.")
    # Sample Placeholder
    st.image("https://via.placeholder.com/800x400.png?text=Upload+Image+to+See+AI+Magic", use_container_width=True)