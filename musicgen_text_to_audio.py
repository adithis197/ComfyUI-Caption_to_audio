from audiocraft.models import MusicGen
import torchaudio
import os

# Load model once globally
model = MusicGen.get_pretrained('facebook/musicgen-small')
model.set_generation_params(duration=10)  # 10 seconds of music

class TextToMusicGenAudio:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "music_prompt": ("STRING", {"forceInput": True}),
                "duration": ("INT", {"default": 10, "min": 5, "max": 30}),
                "save_path": ("STRING", {"default": "/scratch/user/adithis_197/ComfyUI/output/musicgen_output.wav"})
            }
        }

    RETURN_TYPES = ("AUDIO",)
    RETURN_NAMES = ("audio",)
    FUNCTION = "generate_music"
    CATEGORY = "musicgen"

    def generate_music(self, music_prompt, duration, save_path):
        model.set_generation_params(duration=duration)
        wav = model.generate([music_prompt])  # [1, channels, samples] or [channels, samples]

        audio = wav[0].cpu()
        # Get audio from model output
# Fix shape to 2D: [channels, samples]
        if audio.dim() == 3:
            audio = audio.squeeze(0)

# Save the 2D tensor
        torchaudio.save(save_path, audio, sample_rate=32000)

# Wrap it back to 3D for ComfyUI's AUDIO format
        return ({
            "waveform": audio.unsqueeze(0),  # [1, channels, samples]
            "sample_rate": 32000
        },)


# Required mappings
NODE_CLASS_MAPPINGS = {
    "TextToMusicGenAudio": TextToMusicGenAudio
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "TextToMusicGenAudio": "Text → MusicGen Audio"
}

