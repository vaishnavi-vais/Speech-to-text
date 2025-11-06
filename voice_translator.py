#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import io
import queue
import threading
import time
from collections import deque
from typing import List, Optional, Tuple

# Set console output encoding to UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
if sys.stderr.encoding != 'utf-8':
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')

import speech_recognition as sr
from gtts import gTTS
from playsound import playsound
import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer

# Constants
MAX_HISTORY = 3  # Number of previous sentences to keep for context
TEMP_AUDIO_FILE = "temp_translation.mp3"
SUPPORTED_LANGUAGES = {
    "en": "English",
    "es": "Spanish",
    "fr": "French",
    "de": "German",
    "it": "Italian",
    "pt": "Portuguese",
    "ru": "Russian",
    "zh": "Chinese",
    "ja": "Japanese",
    "hi": "Hindi",
    "ar": "Arabic",
}

class VoiceTranslator:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.recognizer.pause_threshold = 0.8  # Seconds of silence before considering speech complete
        self.recognizer.energy_threshold = 4000  # Adjust based on your microphone
        self.history = deque(maxlen=MAX_HISTORY)
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = None
        self.tokenizer = None
        self.is_listening = False
        
    def load_model(self, src_lang: str, tgt_lang: str) -> None:
        """Load the translation model for the specified language pair."""
        model_name = f"Helsinki-NLP/opus-mt-{src_lang}-{tgt_lang}"
        print(f"🔍 Loading translation model: {model_name}")
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(model_name)
            self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name).to(self.device)
            print("✅ Model loaded successfully!")
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            print("Please check if the language pair is supported by the model.")
            raise

    def listen(self) -> Optional[str]:
        """Listen to microphone input and return recognized text."""
        with sr.Microphone() as source:
            print("\n🎤 Listening... (say 'quit' to exit)")
            try:
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                text = self.recognizer.recognize_google(audio)
                print(f"🎤 You said: {text}")
                return text.lower()
            except sr.WaitTimeoutError:
                print("⌛ No speech detected. Please try again.")
                return None
            except sr.UnknownValueError:
                print("❌ Could not understand audio. Please try again.")
                return None
            except Exception as e:
                print(f"❌ Error: {e}")
                return None

    def translate(self, text: str) -> str:
        """Translate text using the loaded model."""
        if not self.model or not self.tokenizer:
            raise ValueError("Model not loaded. Call load_model() first.")
            
        # Add context from history
        context = " ".join(self.history) + " " if self.history else ""
        input_text = f"{context}{text}"
        
        # Tokenize and translate
        inputs = self.tokenizer([input_text], return_tensors="pt").to(self.device)
        output = self.model.generate(**inputs)
        translated_text = self.tokenizer.decode(output[0], skip_special_tokens=True)
        
        # Update history
        self.history.append(text)
        
        return translated_text

    def speak(self, text: str, lang: str) -> None:
        """Convert text to speech and play it."""
        print(f"🔊 Playing translation: {text}")
        try:
            tts = gTTS(text=text, lang=lang, slow=False)
            tts.save(TEMP_AUDIO_FILE)
            playsound(TEMP_AUDIO_FILE)
            os.remove(TEMP_AUDIO_FILE)
        except Exception as e:
            print(f"❌ Error in text-to-speech: {e}")

    def run(self, src_lang: str, tgt_lang: str) -> None:
        """Run the main translation loop."""
        print(f"\n🌍 Starting translation from {SUPPORTED_LANGUAGES.get(src_lang, src_lang)} "
              f"to {SUPPORTED_LANGUAGES.get(tgt_lang, tgt_lang)}")
        print("Say something in the source language (say 'quit' to exit)...")
        
        try:
            self.load_model(src_lang, tgt_lang)
            
            while True:
                # Listen for input
                text = self.listen()
                if not text:
                    continue
                    
                if "quit" in text:
                    print("👋 Exiting...")
                    break
                
                # Translate
                print("🔤 Translating...")
                try:
                    translated = self.translate(text)
                    print(f"🌐 Translated: {translated}")
                    self.speak(translated, tgt_lang)
                except Exception as e:
                    print(f"❌ Translation error: {e}")
                    
        except KeyboardInterrupt:
            print("\n👋 Exiting...")
        except Exception as e:
            print(f"\n❌ An error occurred: {e}")
        finally:
            # Cleanup
            if os.path.exists(TEMP_AUDIO_FILE):
                os.remove(TEMP_AUDIO_FILE)


def get_language_input(prompt: str) -> str:
    """Get and validate language input from user."""
    while True:
        print("\n" + "="*50)
        print("Supported language codes:")
        for code, name in SUPPORTED_LANGUAGES.items():
            print(f"{code}: {name}")
            
        lang = input(f"\n{prompt} (e.g., 'en' for English): ").strip().lower()
        
        if lang in SUPPORTED_LANGUAGES:
            return lang
        print(f"❌ Unsupported language code: {lang}. Please try again.")


def main():
    print("""
    🌟 Voice Translator 🌟
    ====================
    This tool translates your speech in real-time using AI.
    First, let's set up the source and target languages.
    """)
    
    # Get language preferences
    src_lang = get_language_input("Enter SOURCE language code")
    tgt_lang = get_language_input("Enter TARGET language code")
    
    if src_lang == tgt_lang:
        print("❌ Source and target languages cannot be the same.")
        return
    
    # Initialize and run the translator
    translator = VoiceTranslator()
    translator.run(src_lang, tgt_lang)


if __name__ == "__main__":
    main()
