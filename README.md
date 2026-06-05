<<<<<<< HEAD
# AI Meeting Assistant

## Overview

AI Meeting Assistant is an AI-powered application that converts meeting audio into text, generates concise summaries, extracts action items, and exports results to Excel. The project is designed to improve meeting productivity by automatically organizing and structuring information from audio recordings.

## Features

* Upload meeting audio files (MP3, WAV, M4A)
* Speech-to-Text transcription using Whisper AI
* Automatic meeting summarization
* Action item and responsibility extraction
* Excel export for task tracking
* Interactive Streamlit web interface

## Tech Stack

* Python
* Streamlit
* OpenAI Whisper
* Pandas
* OpenPyXL
* FFmpeg

## Project Workflow

1. Upload meeting audio
2. Convert speech to text using Whisper
3. Generate meeting summary
4. Extract action items and responsibilities
5. Export results to Excel

## Project Structure

meeting-ai-assistant/

├── app.py

├── requirements.txt

├── README.md

├── utils/

│   ├── transcription.py

│   ├── summarizer.py

│   └── action_items.py

├── uploads/

└── sample_audio/

## Installation

```bash
git clone <repository-url>
cd meeting-ai-assistant

python -m venv venv
venv\Scripts\activate

pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```

## Future Improvements

* Speaker diarization
* PDF report generation
* Meeting sentiment analysis
* Advanced NLP-based action item extraction
* Cloud deployment
