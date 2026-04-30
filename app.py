import streamlit as st
from src.predict import predict_role_with_confidence
from src.utils import extract_text_from_pdf

# Page config
st.set_page_config(page_title="AI Resume Analyzer", page_icon="🚀", layout="centered")

# Custom CSS
st.markdown("""
<style>
.main {
    background-color: #0E1117;
}
.title {
    text-align: center;
    font-size: 40px;
    font-weight: bold;
    color: #00ADB5;
}
.subtitle {
    text-align: center;
    font-size: 18px;
    color: #EEEEEE;
}
</style>
""", unsafe_allow_html=True)

# Title
st.markdown('<div class="title">🚀 AI Resume Analyzer</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Upload your resume and get instant job prediction</div>', unsafe_allow_html=True)

st.write("")

# Upload section
st.markdown("### 📄 Upload Resume")
file = st.file_uploader("", type=["pdf"])

# Processing
if file:
    with st.spinner("Analyzing your resume..."):
        text = extract_text_from_pdf(file)

    # Preview
    with st.expander("🔍 Resume Preview"):
        st.write(text[:1000])

    st.write("")

    # Button
    if st.button("🚀 Analyze Resume"):
        result, prob = predict_role_with_confidence(text)

        st.markdown("### 🎯 Prediction Result")
        st.success(f"💼 Predicted Role: {result}")

        st.write(f"📊 Confidence: {prob*100:.2f}%")

        st.progress(int(prob * 100))

        st.info("💡 Tip: Improve your resume by adding more relevant skills for this role.")

# Footer
st.markdown("---")
st.markdown("Made by Adhithya")