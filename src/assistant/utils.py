import os
import tempfile
import sounddevice as sd
import soundfile as sf
from openai import OpenAI
from typing import Optional

class AudioUtils:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise ValueError("OpenAI API key not found")
        self.client = OpenAI(api_key=self.api_key)

    def record_audio(self, duration: int = 5, samplerate: int = 16000) -> str:
        print(f"🎙 Recording for {duration} seconds...")
        recording = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="float32")
        sd.wait()

        tmp_file = tempfile.NamedTemporaryFile(delete=False, suffix=".wav")
        sf.write(tmp_file.name, recording, samplerate)
        print(f"✅ Audio saved: {tmp_file.name}")
        return tmp_file.name

    def transcribe_audio(self, file_path: str) -> str:
        with open(file_path, "rb") as f:
            transcript = self.client.audio.transcriptions.create(
                model="whisper-1",
                file=f,
                response_format="text"
            )
        return transcript.strip()

    def text_to_speech(self, text: str, output_file: str = "output.mp3"):
        response = self.client.audio.speech.create(
            model="tts-1",
            voice="alloy",
            input=text,
            format="mp3"
        )
        response.stream_to_file(output_file)
        
        # Play audio
        data, samplerate = sf.read(output_file)
        sd.play(data, samplerate)
        sd.wait()