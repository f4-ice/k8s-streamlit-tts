import streamlit as st
from elevenlabs.client import ElevenLabs
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Initialize ElevenLabs client
api_key = os.getenv("ELEVEN_LABS_API_KEY")

if not api_key:
    st.error("API Key not found. Please check your .env file.")
else:
    client = ElevenLabs(api_key=api_key)

    st.title("🗣️ Text to Speech with ElevenLabs")

    # Input text
    text_input = st.text_area("Enter text to convert to speech:", height=150)

    # Voice selection (optional, using default for now or fetching list)
    # handling voice selection might be complex without knowing available voices, 
    # so we'll start with a default or let the user type a voice ID if needed, 
    # but for simplicity let's fetching voices first.
    try:
        response = client.voices.get_all()
        # The response object has a 'voices' attribute which is a list of Voice objects
        voices = response.voices
        voice_options = {v.name: v.voice_id for v in voices}
        selected_voice_name = st.selectbox("Select a voice:", list(voice_options.keys()))
        selected_voice_id = voice_options[selected_voice_name]
    except Exception as e:
        # Check for permission error specifically to show a cleaner message
        error_str = str(e)
        if "missing_permissions" in error_str:
            st.warning("⚠️ Restricted API Key: 'voices_read' permission is missing. Using default voice.")
        else:
            # Clean up the generic error message to avoid showing raw headers
            st.warning("Could not fetch voices. Using default.")
        selected_voice_id = "ssRMmwGSTC4KIdAVjrRu" 

    if st.button("Generate Speech"):
        if text_input:
            try:
                with st.spinner("Generating audio..."):
                    audio = client.text_to_speech.convert(
                        text=text_input,
                        voice_id=selected_voice_id,
                        model_id="eleven_monolingual_v1"
                    )
                    
                    # The generate method returns a generator (bytes), we need to consume it
                    audio_bytes = b"".join(audio)
                    
                    st.audio(audio_bytes, format="audio/mp3")
                    st.success("Audio generated successfully!")
            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.warning("Please enter some text.")
