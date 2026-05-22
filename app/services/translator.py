def translate_to_hindi(text: str) -> str:
    try:
        from deep_translator import GoogleTranslator
        translator = GoogleTranslator(source='en', target='hi')
        return translator.translate(text)
    except Exception as e:
        print(f"Translation skipped: {e}")
        return text