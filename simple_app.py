import streamlit as st
import cv2
import numpy as np
from PIL import Image
import easyocr

# Page config
st.set_page_config(page_title="Kannada Number Plate Detection", layout="wide")
st.title("🚘 Kannada Vehicle Number Plate Detection")
st.markdown("*Detect and recognize Kannada vehicle registration plates*")

# Initialize OCR for Kannada
@st.cache_resource
def load_kannada_ocr():
    try:
        reader = easyocr.Reader(['kn'], gpu=False, download_enabled=True)
        st.sidebar.success("✓ Kannada OCR model loaded successfully")
        return reader
    except Exception as e:
        st.sidebar.error(f"❌ Failed to load Kannada model: {str(e)}")
        return None

reader = load_kannada_ocr()

# Upload image
uploaded_file = st.file_uploader("Upload a Kannada number plate image", type=["jpg", "jpeg", "png", "bmp"])

if uploaded_file:
    if reader is None:
        st.error("❌ Kannada OCR model is not available. Please check your setup.")
    else:
        # Read image
        image = Image.open(uploaded_file)
        image_cv = cv2.cvtColor(np.array(image), cv2.COLOR_RGB2BGR)
        
        # Display original
        col1, col2 = st.columns([1, 2])
        
        with col1:
            st.subheader("Original Image")
            st.image(image)
        
        with col2:
            st.subheader("Kannada Number Plate Detection")
            
            # Detect Kannada text
            with st.spinner("Detecting Kannada number plate..."):
                try:
                    result = reader.readtext(image_cv)
                    
                    if result:
                        detected_text = "\n".join([item[1] for item in result])
                        confidence = np.mean([item[2] for item in result])
                        
                        st.markdown("**Detected Kannada Text:**")
                        st.text_input("Number Plate Text", value=detected_text, disabled=True)
                        st.metric("Average Confidence", f"{confidence:.1%}")
                        
                        # Show detailed results
                        st.markdown("**Detailed Detection:**")
                        for i, (bbox, text, conf) in enumerate(result, 1):
                            st.write(f"{i}. {text} (Confidence: {conf:.1%})")
                    else:
                        st.warning("⚠️ No Kannada text detected in the image")
                except Exception as e:
                    st.error(f"❌ Error during Kannada detection: {str(e)}")
                    