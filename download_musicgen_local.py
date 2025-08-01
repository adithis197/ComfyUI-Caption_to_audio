from audiocraft.models import MusicGen
import torch
import os

local_path = "/scratch/user/adithis_197/ComfyUI/models/facebook_musicgen_small"
os.makedirs(local_path, exist_ok=True)

device = "cuda" if torch.cuda.is_available() else "cpu"
model = MusicGen.get_pretrained("facebook/musicgen-small")

# Save the underlying LM (language model)
torch.save(model.lm.state_dict(), os.path.join(local_path, "state_dict.bin"))

# Save the config
with open(os.path.join(local_path, "config.txt"), "w") as f:
    f.write(str(model.cfg))
model.to(device)

