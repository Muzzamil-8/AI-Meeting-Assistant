import os
import whisper
import tempfile

# Add FFmpeg folder to PATH before loading Whisper
ffmpeg_folder = r"C:\Users\muzza\meeting-ai-assistant\ffmpeg-8.1.1-essentials_build\bin"
os.environ["PATH"] = ffmpeg_folder + os.pathsep + os.environ["PATH"]

model = whisper.load_model("base")

def transcribe_audio(uploaded_file):

    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(uploaded_file.read())
        temp_path = tmp.name

    result = model.transcribe(temp_path)

    return result["text"]