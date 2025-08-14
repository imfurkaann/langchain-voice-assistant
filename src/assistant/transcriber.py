from __future__ import annotations
from typing import Optional
from openai import OpenAI

class Transcriber:
    def __init__(self, client: OpenAI, whisper_model: str = "whisper-1"):
        self.client = client
        self.model = whisper_model

    def transcribe_wav(self, wav_path: str) -> str:
        with open(wav_path, "rb") as f:
            resp = self.client.audio.transcriptions.create(
                model=self.model,
                file=f,
                response_format="text",
            )
        return resp.strip()