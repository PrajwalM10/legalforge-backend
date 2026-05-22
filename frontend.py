import streamlit as st
import requests
import json
from datetime import datetime

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="LegalForge AI | Contract Intelligence",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS (modern, clean, Indian SMB focused) ----------
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400;14..32,500;14..32,600;14..32,700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Main background and text */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e9edf2 100%);
    }
    
    /* Card styling */
    .risk-card {
        background: white;
        border-radius: 24px;
        padding: 1.5rem;
        box-shadow: 0 8px 20px rgba(0,0,0,0.05);
        margin-bottom: 1.5rem;
        transition: transform 0.2s;
    }
    .risk-card:hover {
        transform: translateY(-3px);
    }
    
    /* Clause expander header */
    .streamlit-expanderHeader {
        font-weight: 600;
        background: white;
        border-radius: 16px;
    }
    
    /* Buttons */
    .stButton button {
        border-radius: 40px;
        font-weight: 500;
        transition: all 0.2s;
    }
    .stButton button:hover {
        transform: scale(1.02);
    }
    
    /* Risk badges */
    .risk-high {
        background: #ffebee;
        color: #c62828;
        padding: 4px 12px;
        border-radius: 40px;
        display: inline-block;
        font-weight: 600;
    }
    .risk-medium {
        background: #fff8e1;
        color: #f57c00;
        padding: 4px 12px;
        border-radius: 40px;
        display: inline-block;
        font-weight: 600;
    }
    .risk-low {
        background: #e8f5e9;
        color: #2e7d32;
        padding: 4px 12px;
        border-radius: 40px;
        display: inline-block;
        font-weight: 600;
    }
    
    /* Progress bar custom */
    .stProgress > div > div {
        border-radius: 20px;
    }
    
    /* Footer */
    .footer {
        text-align: center;
        padding: 2rem;
        font-size: 0.8rem;
        color: #6c757d;
        border-top: 1px solid #dee2e6;
        margin-top: 3rem;
    }
    
    /* Hero section */
    .hero {
        background: linear-gradient(135deg, #1a2a6c, #b21f1f, #fdbb4d);
        background-size: 200% 200%;
        animation: gradient 8s ease infinite;
        border-radius: 32px;
        padding: 2rem;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    /* File uploader */
    .uploadedFile {
        border: 2px dashed #1a2a6c;
        border-radius: 24px;
        padding: 2rem;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# ---------- HEADER / HERO ----------
st.markdown("""
<div class="hero">
    <h1>⚖️ LegalForge AI</h1>
    <p style="font-size: 1.2rem;">Instant contract risk analysis for Indian SMBs</p>
    <p style="font-size: 0.9rem; opacity: 0.9;">Powered by Indian law context • Hindi translations • Lawyer review option</p>
</div>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/contract.png", width=80)
    st.markdown("### About LegalForge")
    st.markdown("""
    **For Indian entrepreneurs, freelancers, and small businesses.**
    
    - 🔍 Clause‑by‑clause risk scoring  
    - 📊 Financial, IP, operational risks  
    - 🇮🇳 Trained on Indian Contract Act  
    - 🗣️ Plain‑language Hindi translation  
    - 👨‍⚖️ One‑click lawyer review  
    """)
    st.divider()
    st.markdown("### API Status")
    api_url = st.text_input("Backend URL", value="http://localhost:8000")
    if st.button("🔄 Check Connection", use_container_width=True):
        try:
            resp = requests.get(f"{api_url}/", timeout=3)
            if resp.status_code == 200:
                st.success("✅ Backend is running")
            else:
                st.error("❌ Backend error")
        except:
            st.error("❌ Cannot connect. Start uvicorn.")

# ---------- MAIN AREA ----------
st.markdown("## 📄 Upload your contract")
uploaded_file = st.file_uploader("Drag & drop or click to upload PDF", type=["pdf"], label_visibility="collapsed")

if uploaded_file is not None:
    with st.spinner("🔍 Analyzing clauses... this may take a few seconds"):
        try:
            files = {"file": (uploaded_file.name, uploaded_file.getvalue(), "application/pdf")}
            response = requests.post(f"{api_url}/api/v1/analyze", files=files, timeout=60)
            
            if response.status_code == 200:
                result = response.json()
                st.balloons()
                
                # ----- Overall Risk Score -----
                score = result['overall_risk_score']
                st.markdown("## 📊 Overall Risk Score")
                col1, col2 = st.columns([2, 1])
                with col1:
                    st.progress(int(score))
                with col2:
                    st.metric("Risk %", f"{score:.1f}%")
                
                # Risk level message
                if score > 70:
                    st.error("🔴 **HIGH RISK** – We strongly recommend a lawyer review.")
                elif score > 30:
                    st.warning("🟡 **MEDIUM RISK** – Review critical clauses carefully.")
                else:
                    st.success("🟢 **LOW RISK** – Standard clauses, generally safe.")
                
                # ----- Clause Analysis Cards -----
                st.markdown("## 📑 Clause‑by‑Clause Analysis")
                
                for idx, clause in enumerate(result['clauses'], 1):
                    # Determine badge class
                    if clause['risk_level'] == "High":
                        badge = '<span class="risk-high">⚠️ High Risk</span>'
                    elif clause['risk_level'] == "Medium":
                        badge = '<span class="risk-medium">⚡ Medium Risk</span>'
                    else:
                        badge = '<span class="risk-low">✅ Low Risk</span>'
                    
                    with st.expander(f"**Clause {idx}** – {clause['risk_type']} risk {badge}", expanded=False):
                        st.markdown(f"**📝 Clause text:**")
                        st.info(clause['clause_text'])
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            st.markdown("**🇬🇧 English assessment:**")
                            st.write(clause['reason'])
                        with col_b:
                            if clause.get('reason_hindi'):
                                st.markdown("**🇮🇳 हिंदी में:**")
                                st.write(clause['reason_hindi'])
                            else:
                                st.markdown("**🇮🇳 हिंदी:** अनुवाद उपलब्ध नहीं")
                        
                        # Lawyer review button (only for high risk)
                        if clause['risk_level'] == "High":
                            if st.button(f"👨‍⚖️ Request Lawyer Review – Clause {idx}", key=f"review_{idx}"):
                                review_payload = {
                                    "contract_id": result['filename'],
                                    "clause_text": clause['clause_text'],
                                    "risk_level": clause['risk_level'],
                                    "reason": clause['reason']
                                }
                                review_resp = requests.post(
                                    f"{api_url}/api/v1/request-review",
                                    json=review_payload
                                )
                                if review_resp.status_code == 200:
                                    st.success("✅ Request logged! A lawyer will contact you within 24 hours.")
                                else:
                                    st.error("Failed to send review request. Please try again.")
                
                # Download button
                st.divider()
                col_d1, col_d2, col_d3 = st.columns([1,2,1])
                with col_d2:
                    st.download_button(
                        label="📥 Download Full Report (JSON)",
                        data=json.dumps(result, indent=2, ensure_ascii=False),
                        file_name=f"legalforge_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json",
                        use_container_width=True
                    )
            else:
                st.error(f"API returned error {response.status_code}")
                st.text(response.text)
        except Exception as e:
            st.error(f"Connection error: {e}")
            st.info("Make sure the backend is running: `uvicorn app.main:app --reload`")

# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    <p>LegalForge AI – Built for Indian SMBs | v2.0.0</p>
    <p style="font-size:0.7rem;">⚠️ This tool provides AI‑assisted analysis, not legal advice. Consult a qualified lawyer for binding decisions.</p>
    <p style="font-size:0.7rem;">📧 support@legalforge.ai (demo)</p>
</div>
""", unsafe_allow_html=True)