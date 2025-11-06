# 🌍 Voice Translator

A real-time voice-to-voice translation tool that uses offline translation models for privacy and reliability. The translator maintains context from previous translations to provide more accurate results.

## ✨ Features

- 🎤 Real-time speech recognition
- 🌐 Offline translation using Hugging Face models
- 🔊 Text-to-speech output in the target language
- 🧠 Context-aware translation (remembers previous sentences)
- 🚀 No API keys required
- 💻 Works offline after initial setup

## 🛠️ Installation

1. **Prerequisites**
   - Python 3.8 or higher
   - FFmpeg (required for audio processing)
     - On Windows: Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH
     - On macOS: `brew install ffmpeg`
     - On Ubuntu/Debian: `sudo apt install ffmpeg`

2. **Install Python Dependencies**
   ```bash
   pip install torch torchaudio torchvision
   pip install SpeechRecognition gTTS playsound pyaudio
   pip install transformers sentencepiece
   ```

   Note: If you encounter issues with PyAudio, try these platform-specific commands:
   - Windows: `pip install pipwin` then `pipwin install pyaudio`
   - macOS: `brew install portaudio` then `pip install pyaudio`
   - Linux: `sudo apt-get install python3-pyaudio`

## 🚀 Usage

1. Run the script:
   ```bash
   python voice_translator.py
   ```

2. Follow the prompts to select source and target languages using their language codes (e.g., 'en' for English, 'es' for Spanish).

3. Start speaking when you see the "🎤 Listening..." prompt. The system will:
   - Capture your voice input
   - Display the recognized text
   - Translate it to the target language
   - Speak the translation aloud

4. To exit, say "quit" when the microphone is active.

## 🌍 Supported Languages

| Code | Language   |
|------|------------|
| en   | English    |
| es   | Spanish    |
| fr   | French     |
| de   | German     |
| it   | Italian    |
| pt   | Portuguese |
| ru   | Russian    |
| zh   | Chinese    |
| ja   | Japanese   |
| hi   | Hindi      |
| ar   | Arabic     |

## 🔍 Notes

- First-time usage will download the translation model (can be several hundred MB)
- Translation quality depends on the available models from Helsinki-NLP
- For best results, speak clearly and in a quiet environment
- The system maintains context from the last few sentences for better translation quality

## ⚠️ Troubleshooting

- **Microphone not working**:
  - Check if another application is using the microphone
  - Verify PyAudio is installed correctly
  - Try adjusting the energy threshold in the code if having trouble with detection

- **Model download issues**:
  - Check your internet connection
  - The first run will take longer as it downloads the model
  - Models are cached in your home directory under `.cache/huggingface`

## 📝 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [Google's Speech Recognition](https://pypi.org/project/SpeechRecognition/)
- [gTTS (Google Text-to-Speech)](https://gtts.readthedocs.io/)
