from __future__ import annotations
from openai import OpenAI

class TextToSpeech:
    def __init__(self, client: OpenAI, tts_model: str = "tts-1", voice: str = "alloy", fmt: str = "mp3"):
        self.client = client
        self.model = tts_model
        self.voice = voice
        self.fmt = fmt

    def synthesize(self, text: str, out_path: str) -> str:
        resp = self.client.audio.speech.create(
            model=self.model,
            voice=self.voice,
            input=text,
            format=self.fmt,
        )
        resp.stream_to_file(out_path)
        return out_path