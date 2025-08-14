from pydantic import BaseSettings, Field

class Config(BaseSettings):
    # OpenAI
    openai_api_key: str = Field(..., env="OPENAI_API_KEY")
    chat_model: str = Field("gpt-3.5-turbo", env="OPENAI_CHAT_MODEL")
    whisper_model: str = Field("whisper-1", env="OPENAI_WHISPER_MODEL")
    tts_model: str = Field("tts-1", env="OPENAI_TTS_MODEL")
    voice: str = Field("alloy", env="VOICE")

    # Audio
    sample_rate: int = Field(16000, env="SAMPLE_RATE")
    channels: int = Field(1, env="CHANNELS")
    chunk_seconds: float = Field(0.5, env="CHUNK_SECONDS")
    output_speech_format: str = Field("mp3", env="OUTPUT_SPEECH_FORMAT")

    # App
    csv_path: str = Field("data/logs/conversations.csv", env="CSV_PATH")
    system_prompt: str = Field(
        "Sen insanlar için eğitimli, nazik ve yardımsever bir sesli asistansın. Cevaplarını net ve kısa ver.",
        env="SYSTEM_PROMPT",
    )

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"