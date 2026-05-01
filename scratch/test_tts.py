import os
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("ELEVENLABS_API_KEY")
print(f"API Key: {api_key[:10]}...")

from elevenlabs.client import ElevenLabs
client = ElevenLabs(api_key=api_key)

try:
    print("Generating audio...")
    audio_generator = client.text_to_speech.convert(
        text="Hello world test.",
        voice_id="21m00Tcm4TlvDq8ikWAM",
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128"
    )
    
    with open("audio_test.mp3", "wb") as f:
        for chunk in audio_generator:
            if chunk:
                f.write(chunk)
    print("Success! audio_test.mp3 created.")
except Exception as e:
    print(f"Failed: {e}")
