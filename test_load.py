import torch
from diffusers import LTXPipeline

print("Test chargement LTXPipeline...")
try:
    pipe = LTXPipeline.from_pretrained("Lightricks/LTX-Video", torch_dtype=torch.bfloat16)
    print("Modèle téléchargé et instancié avec succès.")
    pipe.enable_model_cpu_offload()
    print("Offload activé avec succès.")
except Exception as e:
    print(f"Erreur test: {e}")
