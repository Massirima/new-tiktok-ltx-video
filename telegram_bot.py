import os
import asyncio
import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
from dotenv import load_dotenv
import torch
from diffusers import LTXPipeline
from diffusers.utils import export_to_video

# Configuration du logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# Chargement des variables d'environnement
load_dotenv()
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")

if not TELEGRAM_TOKEN:
    print("ERREUR: Le token Telegram n'est pas défini dans le fichier .env")
    exit(1)

print("Chargement du modèle LTX-Video en mémoire locale... (Cela peut prendre un peu de temps)")
# Chargement du pipeline (en mode CPU pour éviter le crash lié à la Quadro T1000 et Python 3.14)
pipe = LTXPipeline.from_pretrained("Lightricks/LTX-Video", torch_dtype=torch.bfloat16)

def generate_video_sync(prompt, output_path):
    """Fonction synchrone pour générer la vidéo localement."""
    # LTX-Video a une limite stricte de tokens. On prévient l'erreur de longueur de séquence (max 128 tokens)
    prompt_words = prompt.split()
    if len(prompt_words) > 70:
        logger.warning("Prompt trop long (plus de 70 mots). Il sera tronqué par le modèle.")
    
    # Génération
    video_frames = pipe(
        prompt=prompt,
        negative_prompt="worst quality, inconsistent motion, blurry, jittery, distorted",
        width=704,
        height=480,
        num_frames=81,      # Environ 3 secondes à 24 fps (pour tester, plus rapide)
        num_inference_steps=40,
    ).frames[0]
    
    export_to_video(video_frames, output_path, fps=24)
    return output_path

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "Salut ! Je suis votre bot de création TikTok LTX (Version Locale).\n"
        "Envoyez-moi simplement un texte (prompt) d'environ 60-70 mots maximum pour générer votre vidéo."
    )

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    prompt = update.message.text
    
    # Vérification de la taille
    if len(prompt.split()) > 75:
        await update.message.reply_text(
            "⚠️ **Attention :** Votre prompt est trop long (plus de 75 mots). "
            "Le modèle LTX-Video ne peut lire que 128 tokens maximum. "
            "Veuillez le raccourcir avant de l'envoyer.", 
            parse_mode="Markdown"
        )
        return
        
    status_message = await update.message.reply_text("🎬 Génération de la vidéo en cours sur votre processeur... Cela va prendre pas mal de temps (Local). Veuillez patienter ☕.")
    
    user_id = update.effective_user.id
    output_filename = f"output_{user_id}.mp4"
    
    try:
        # Exécuter la génération dans un thread séparé pour ne pas bloquer le bot
        loop = asyncio.get_running_loop()
        await loop.run_in_executor(None, generate_video_sync, prompt, output_filename)
        
        await status_message.edit_text("✅ Génération terminée ! Envoi de la vidéo...")
        
        with open(output_filename, 'rb') as video_file:
            await update.message.reply_video(
                video=video_file, 
                caption=f"Prompt : {prompt}", 
                read_timeout=120, 
                write_timeout=120
            )
            
    except Exception as e:
        logger.error(f"Erreur lors de la génération: {e}")
        await status_message.edit_text("❌ Une erreur s'est produite lors de la génération. Consultez les logs.")
        
    finally:
        # Nettoyage du fichier vidéo généré
        if os.path.exists(output_filename):
            os.remove(output_filename)

def main() -> None:
    application = Application.builder().token(TELEGRAM_TOKEN).build()
    
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    
    print("========================================")
    print("Bot LTX-Video (Local) est en ligne ! Envoyez un texte sur Telegram.")
    print("========================================")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == "__main__":
    main()
