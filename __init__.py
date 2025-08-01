from .musicgen_text_to_audio import TextToMusicGenAudio

NODE_CLASS_MAPPINGS = {
    "TextToMusicGenAudio": TextToMusicGenAudio
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "TextToMusicGenAudio": "Text → Audio (MusicGen)"
}
__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

