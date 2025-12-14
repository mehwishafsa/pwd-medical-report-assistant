"""
PwD Interactive Medical Report & Policy Assistant (India)
A Streamlit application for simplifying medical reports and suggesting government benefits
"""

import streamlit as st
import os
from dotenv import load_dotenv
import speech_recognition as sr
from gtts import gTTS
import tempfile

# Import custom modules
from utils import extract_text_from_pdf, extract_report_features, clean_text, format_policy_card
from policies import match_policies, INDIAN_PWD_POLICIES
from llm_handler import LLMHandler, DEMO_MODE

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="PwD Medical Report Assistant",
    page_icon="♿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "report_text" not in st.session_state:
    st.session_state.report_text = ""
if "simplified_report" not in st.session_state:
    st.session_state.simplified_report = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "high_contrast" not in st.session_state:
    st.session_state.high_contrast = False
if "large_font" not in st.session_state:
    st.session_state.large_font = False

# Initialize LLM handler
@st.cache_resource
def get_llm_handler():
    api_key = os.getenv("GOOGLE_API_KEY")
    return LLMHandler(api_key)

llm = get_llm_handler()

# Custom CSS for accessibility
def apply_custom_styles():
    if st.session_state.high_contrast:
        contrast_css = """
        <style>
        .stApp {
            background-color: #000000;
            color: #FFFF00;
        }
        .stTextInput > div > div > input {
            background-color: #000000;
            color: #FFFF00;
        }
        </style>
        """
        st.markdown(contrast_css, unsafe_allow_html=True)
    
    if st.session_state.large_font:
        font_css = """
        <style>
        .stApp {
            font-size: 1.3em;
        }
        </style>
        """
        st.markdown(font_css, unsafe_allow_html=True)

apply_custom_styles()

# Sidebar
with st.sidebar:
    st.title("♿ PwD Assistant")
    st.markdown("---")
    
    st.subheader("About")
    st.info("""
    This tool helps persons with disabilities (PwD) and caregivers:
    - Simplify complex medical reports
    - Get answers about medical conditions
    - Discover government benefits in India
    """)
    
    if DEMO_MODE:
        st.warning("🔧 **DEMO MODE ACTIVE**\n\nAPI integration not enabled. App shows realistic mock responses.")
    
    st.markdown("---")
    st.subheader("Quick Guide")
    st.markdown("""
    1. 📄 Upload or paste your medical report
    2. 🧾 Get simplified explanation
    3. 💬 Ask questions about the report
    4. 🏛️ Check eligible government schemes
    """)

# Main header
st.title("🏥 PwD Interactive Medical Report & Policy Assistant")
st.markdown("**Simplifying Medical Information • Connecting to Benefits • Empowering Persons with Disabilities**")
st.markdown("---")

# Input Section
st.header("📥 Step 1: Provide Medical Report")

input_method = st.radio(
    "Choose input method:",
    ["📝 Paste Text", "📄 Upload File (PDF/TXT)", "🎤 Voice Input"],
    horizontal=True
)

report_text = ""

if input_method == "📝 Paste Text":
    report_text = st.text_area(
        "Paste your medical report here:",
        height=200,
        placeholder="Copy and paste the medical report text here...",
        help="Paste the complete medical report for analysis"
    )

elif input_method == "📄 Upload File (PDF/TXT)":
    uploaded_file = st.file_uploader(
        "Upload medical report",
        type=["pdf", "txt"],
        help="Upload a PDF or text file containing the medical report"
    )
    
    if uploaded_file is not None:
        with st.spinner("📖 Reading file..."):
            if uploaded_file.type == "application/pdf":
                report_text = extract_text_from_pdf(uploaded_file)
            else:
                report_text = uploaded_file.read().decode("utf-8")
            
            st.success(f"✅ File loaded successfully! ({len(report_text)} characters)")

elif input_method == "🎤 Voice Input":
    st.info("🎤 Click the button below and speak your medical report")
    
    if st.button("🎙️ Start Recording", type="primary"):
        recognizer = sr.Recognizer()
        
        try:
            with sr.Microphone() as source:
                st.warning("🔴 Listening... Speak now!")
                recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=30)
                
                with st.spinner("🔄 Converting speech to text..."):
                    report_text = recognizer.recognize_google(audio)
                    st.success("✅ Speech converted successfully!")
                    st.text_area("Recognized text:", report_text, height=150)
        
        except sr.WaitTimeoutError:
            st.error("⏱️ No speech detected. Please try again.")
        except sr.UnknownValueError:
            st.error("❌ Could not understand audio. Please speak clearly.")
        except sr.RequestError as e:
            st.error(f"❌ Speech recognition service error: {e}")
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Store report in session state
if report_text:
    st.session_state.report_text = clean_text(report_text)

# Show processing button
if st.session_state.report_text:
    st.markdown("---")
    if st.button("🚀 Process Report", type="primary", use_container_width=True):
        with st.spinner("🔄 Analyzing report..."):
            # Extract features
            features = extract_report_features(st.session_state.report_text)
            st.session_state.features = features
            st.success("✅ Report processed successfully!")

# Main content tabs
if st.session_state.report_text:
    st.markdown("---")
    
    tabs = st.tabs(["🧾 Simplified Report", "💬 Ask Questions", "🏛️ Policies & Benefits", "♿ Accessibility Options"])
    
    # Tab 1: Simplified Report
    with tabs[0]:
        st.header("🧾 Simplified Medical Report")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            simplification_mode = st.selectbox(
                "Choose explanation style:",
                ["Very Simple (Non-Medical)", "Bullet-Point Summary", "Caregiver Explanation", "Professional Summary"],
                help="Select how you want the report explained"
            )
        
        with col2:
            if st.button("🔄 Generate", type="primary", use_container_width=True):
                mode_map = {
                    "Very Simple (Non-Medical)": "simple",
                    "Bullet-Point Summary": "bullet",
                    "Caregiver Explanation": "caregiver",
                    "Professional Summary": "professional"
                }
                
                with st.spinner(f"✨ Creating {simplification_mode.lower()}..."):
                    simplified = llm.simplify_report(
                        st.session_state.report_text,
                        mode_map[simplification_mode]
                    )
                    st.session_state.simplified_report = simplified
        
        if st.session_state.simplified_report:
            st.markdown("### 📋 Simplified Explanation")
            st.markdown(st.session_state.simplified_report)
            
            # Text-to-speech option
            if st.button("🔊 Read Aloud", help="Convert to audio"):
                with st.spinner("🎵 Generating audio..."):
                    try:
                        tts = gTTS(text=st.session_state.simplified_report, lang='en', slow=False)
                        with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as fp:
                            tts.save(fp.name)
                            with open(fp.name, "rb") as audio_file:
                                st.audio(audio_file.read(), format="audio/mp3")
                    except Exception as e:
                        st.error(f"Audio generation failed: {e}")
        else:
            st.info("👆 Select a style and click 'Generate' to simplify the report")
    
    # Tab 2: Ask Questions
    with tabs[1]:
        st.header("💬 Ask Questions About Your Report")
        
        st.markdown("""
        Ask questions like:
        - *What does this condition mean?*
        - *What should the patient do next?*
        - *Is this disability permanent?*
        - *What benefits am I eligible for?*
        """)
        
        # Display chat history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
        
        # Chat input
        user_question = st.chat_input("Type your question here...")
        
        if user_question:
            # Add user message
            st.session_state.chat_history.append({"role": "user", "content": user_question})
            
            # Get AI response
            with st.spinner("🤔 Thinking..."):
                answer = llm.answer_question(user_question, st.session_state.report_text)
                st.session_state.chat_history.append({"role": "assistant", "content": answer})
            
            # Rerun to display new messages
            st.rerun()
        
        # Clear chat button
        if st.session_state.chat_history:
            if st.button("🗑️ Clear Chat History"):
                st.session_state.chat_history = []
                st.rerun()
    
    # Tab 3: Policies & Benefits
    with tabs[2]:
        st.header("🏛️ Indian Government Policies & Benefits")
        
        st.info("""
        **📢 Disclaimer:** Eligibility for schemes depends on:
        - Severity of disability (usually 40%+ required)
        - Income criteria (for some schemes)
        - State-specific rules
        - Official medical board certification
        
        Please verify with relevant authorities for final eligibility.
        """)
        
        with st.spinner("🔍 Matching relevant policies..."):
            matched = match_policies(st.session_state.report_text)
        
        st.success(f"✅ Found {len(matched)} relevant schemes for you!")
        
        st.markdown("---")
        
        # Display matched policies
        for i, policy_match in enumerate(matched, 1):
            with st.expander(f"📌 {i}. {policy_match['policy']['name']}", expanded=(i <= 3)):
                st.markdown(format_policy_card(policy_match))
                
                # Relevance indicator
                if policy_match['relevance_score'] > 0:
                    st.progress(min(policy_match['relevance_score'] / 5, 1.0))
                    st.caption(f"Relevance: {policy_match['relevance_score']}/5")
        
        st.markdown("---")
        st.markdown("### 📞 Important Contacts")
        st.markdown("""
        - **National Helpline:** 1800-111-999
        - **UDID Portal:** [www.swavlambancard.gov.in](https://www.swavlambancard.gov.in)
        - **PM-JAY:** [www.pmjay.gov.in](https://www.pmjay.gov.in)
        - **Accessible India:** [www.accessibleindia.gov.in](https://www.accessibleindia.gov.in)
        - **District Social Welfare Office:** Contact your local office
        """)
    
    # Tab 4: Accessibility Options
    with tabs[3]:
        st.header("♿ Accessibility Settings")
        
        st.markdown("Customize the interface for better readability and usability.")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎨 Visual Settings")
            
            high_contrast = st.checkbox(
                "High Contrast Mode",
                value=st.session_state.high_contrast,
                help="Switch to high contrast colors (black background, yellow text)"
            )
            
            large_font = st.checkbox(
                "Large Font Mode",
                value=st.session_state.large_font,
                help="Increase font size throughout the app"
            )
            
            if high_contrast != st.session_state.high_contrast or large_font != st.session_state.large_font:
                st.session_state.high_contrast = high_contrast
                st.session_state.large_font = large_font
                st.rerun()
        
        with col2:
            st.subheader("🔧 Interface Settings")
            
            st.checkbox("Enable Screen Reader Hints", value=True, disabled=True, help="Coming soon")
            st.checkbox("Keyboard Navigation Mode", value=False, disabled=True, help="Coming soon")
            st.checkbox("Reduce Motion", value=False, disabled=True, help="Coming soon")
        
        st.markdown("---")
        st.subheader("💡 Tips for Better Accessibility")
        st.markdown("""
        - Use the **Tab** key to navigate between elements
        - Press **Enter** to activate buttons
        - Use browser zoom (Ctrl/Cmd + Plus/Minus) for additional size control
        - Enable your browser's built-in screen reader if needed
        - All interactive elements have descriptive labels
        """)

else:
    # Show instructions when no report loaded
    st.info("👆 Please provide a medical report using one of the input methods above to get started!")
    
    st.markdown("---")
    st.markdown("### 📝 Sample Medical Report Format")
    st.code("""
Patient Name: [Name]
Date: [Date]
Diagnosis: [Medical Condition]

Clinical Findings:
- [Finding 1]
- [Finding 2]
- [Finding 3]

Functional Limitations:
- [Limitation 1]
- [Limitation 2]

Recommendations:
- [Recommendation 1]
- [Recommendation 2]

Medical Officer Signature: [Name]
Registration No: [Number]
    """, language="text")

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: gray;'>
    <p>🏥 PwD Interactive Medical Report & Policy Assistant | Made with ❤️ for Persons with Disabilities in India</p>
    <p style='font-size: 0.8em;'>This tool provides information only. Always consult medical professionals and government authorities for official advice.</p>
</div>
""", unsafe_allow_html=True)