# Report Simplifier

A Streamlit application that simplifies complex reports using Google Gemini AI.

## Features
- Multiple input methods: text paste, file upload (PDF/TXT), speech-to-text
- 5 simplification styles: Very Simple, Bullet Summary, Study Notes, Executive Summary, Action Items
- Text-to-speech output with MP3 download
- Clean two-column interface

## Setup

1. **Clone or create project folder:**
   ```bash
   mkdir report_simplifier
   cd report_simplifier
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Get Gemini API Key:**
   - Visit: https://makersuite.google.com/app/apikey
   - Create a new API key
   - Create `.env` file with: `GEMINI_API_KEY=your_key_here`

4. **Run the app:**
   ```bash
   streamlit run app.py
   ```

## Windows PyAudio Fix

If PyAudio installation fails on Windows:

**Option 1 - Use pipwin:**
```bash
pip install pipwin
pipwin install pyaudio
```

**Option 2 - Use conda:**
```bash
conda install pyaudio
```

**Option 3 - Skip microphone feature:**
Remove `pyaudio==0.2.14` from requirements.txt and remove speech recognition code.

## Requirements

- Python 3.8+
- Streamlit
- Google Generative AI (Gemini)
- PyPDF2
- SpeechRecognition
- gTTS
- python-dotenv
- PyAudio (for microphone)

## Usage

1. Launch app: `streamlit run app.py`
2. Choose input method (paste/upload/microphone)
3. Select simplification style
4. Click "Simplify Report"
5. Listen to or download MP3 output

## 🖼️ Preview

### Home & Report Simplification
![Home](assets/home.png)

### Policies & Benefits
![Policies](assets/policies.png)



## Notes

- Input is trimmed to 10,000 characters max for performance
- Microphone records up to 30 seconds
- PDF extraction works with text-based PDFs (not scanned images)
- Requires active internet for Gemini API and speech services
"""
