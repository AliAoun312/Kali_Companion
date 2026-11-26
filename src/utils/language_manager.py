import json
import os
from typing import Dict, Optional

class LanguageManager:
    """Manages multilingual support for the cybersecurity chatbot"""
    
    def __init__(self):
        self.current_dir = os.path.dirname(__file__)
        self.translations_dir = os.path.join(os.path.dirname(self.current_dir), 'translations')
        self.supported_languages = {
            'en': 'English',
            'ar': 'العربية',
            'fr': 'Français', 
            'es': 'Español',
            'de': 'Deutsch'
        }
        self.default_language = 'en'
        self._translations_cache = {}
        
    def get_supported_languages(self) -> Dict[str, str]:
        """Get list of supported languages"""
        return self.supported_languages
    
    def load_translations(self, language_code: str) -> Dict[str, str]:
        """Load translations for a specific language"""
        if language_code in self._translations_cache:
            return self._translations_cache[language_code]
            
        if language_code not in self.supported_languages:
            language_code = self.default_language
            
        translation_file = os.path.join(self.translations_dir, f'{language_code}.json')
        
        try:
            with open(translation_file, 'r', encoding='utf-8') as f:
                translations = json.load(f)
                self._translations_cache[language_code] = translations
                return translations
        except FileNotFoundError:
            # Fallback to English if translation file not found
            if language_code != self.default_language:
                return self.load_translations(self.default_language)
            return {}
    
    def get_text(self, key: str, language_code: str, **kwargs) -> str:
        """Get translated text for a specific key and language"""
        translations = self.load_translations(language_code)
        text = translations.get(key, key)
        
        # Handle string formatting
        if kwargs:
            try:
                text = text.format(**kwargs)
            except (KeyError, ValueError):
                pass
                
        return text
    
    def get_cybersecurity_persona(self, language_code: str) -> str:
        """Get cybersecurity persona prompt in specified language"""
        return self.get_text('cybersecurity_persona', language_code)
    
    def detect_language_from_text(self, text: str) -> str:
        """Simple language detection based on common patterns"""
        # Arabic detection
        arabic_chars = sum(1 for char in text if '\u0600' <= char <= '\u06FF')
        if arabic_chars > len(text) * 0.3:
            return 'ar'
            
        # French detection (common French words)
        french_words = ['le', 'la', 'les', 'de', 'du', 'des', 'et', 'est', 'une', 'un', 'pour', 'avec', 'sur']
        text_lower = text.lower()
        french_count = sum(1 for word in french_words if f' {word} ' in f' {text_lower} ')
        if french_count >= 2:
            return 'fr'
            
        # Spanish detection (common Spanish words)
        spanish_words = ['el', 'la', 'los', 'las', 'de', 'del', 'y', 'es', 'una', 'un', 'para', 'con', 'en']
        spanish_count = sum(1 for word in spanish_words if f' {word} ' in f' {text_lower} ')
        if spanish_count >= 2:
            return 'es'
            
        # German detection (common German words)
        german_words = ['der', 'die', 'das', 'und', 'ist', 'ein', 'eine', 'für', 'mit', 'auf', 'von', 'zu']
        german_count = sum(1 for word in german_words if f' {word} ' in f' {text_lower} ')
        if german_count >= 2:
            return 'de'
            
        # Default to English
        return 'en'

# Global instance
language_manager = LanguageManager()