from assistant import (
    Config,
    AudioIO,
    Transcriber,
    TextToSpeech,
    LLM,
    CSVLogger,
    AudioUtils
)

def main():
    # Config
    config = Config()
    
    # Initialize components
    audio_io = AudioIO(sample_rate=config.sample_rate, channels=config.channels)
    transcriber = Transcriber(OpenAI(api_key=config.openai_api_key), config.whisper_model)
    tts = TextToSpeech(OpenAI(api_key=config.openai_api_key), config.tts_model, config.voice, config.output_speech_format)
    logger = CSVLogger(config.csv_path)
    llm = LLM(config, logger)

    try:
        while True:
            print("\nPress Enter to start recording (or say 'exit' to quit)...")
            input()
            
            print("Recording... (Press Enter to stop)")
            audio_io.start_recording()
            input()
            buffer = audio_io.stop_recording()
            
            # Save to temp file
            temp_file = "temp.wav"
            buffer.to_wav(temp_file)
            
            # Transcribe
            user_text = transcriber.transcribe_wav(temp_file)
            print(f"You: {user_text}")
            
            if user_text.lower() in ["çık", "exit", "quit", "stop"]:
                break
                
            # Get response
            response_text = llm.ask(user_text)
            print(f"Assistant: {response_text}")
            
            # Convert to speech
            tts.synthesize(response_text, "response.mp3")
            audio_io.play_wav("response.mp3")
            
    except KeyboardInterrupt:
        print("\nGoodbye!")
        
if __name__ == "__main__":
    main()