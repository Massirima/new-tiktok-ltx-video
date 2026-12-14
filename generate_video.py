import torch
from diffusers import LTXPipeline
from diffusers.utils import export_to_video
import argparse
import sys

def generate_video(prompt, output_path="output.mp4"):
    print("========================================")
    print("Initialisation du générateur LTX-Video")
    print("========================================")
    
    try:
        print("Chargement du modèle LTX-2.5 (Lightricks/LTX-Video)...")
        # On charge le modèle en bfloat16 pour économiser la mémoire
        pipe = LTXPipeline.from_pretrained("Lightricks/LTX-Video", torch_dtype=torch.bfloat16)

        print(f"\nGénération en cours pour le prompt :\n'{prompt}'\n")
        
        # Génération avec des paramètres réduits pour commencer
        video_frames = pipe(
            prompt=prompt,
            width=512,  # Résolution réduite pour éviter les crashs de mémoire
            height=288,
            num_frames=33, # ~1.3 secondes environ pour tester
            num_inference_steps=30,
        ).frames[0]

        print(f"\nSauvegarde de la vidéo sous le nom : {output_path}")
        export_to_video(video_frames, output_path, fps=24)
        print("Opération terminée avec succès !")
        
    except Exception as e:
        print(f"\nUne erreur s'est produite lors de la génération : {e}")
        sys.exit(1)

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Générer une vidéo TikTok avec LTX 2.5")
    parser.add_argument("--prompt", type=str, required=True, help="Le prompt (description) pour générer la vidéo")
    parser.add_argument("--output", type=str, default="tiktok_video.mp4", help="Nom du fichier de sortie (ex: video.mp4)")
    args = parser.parse_args()
    
    generate_video(args.prompt, args.output)
