# 🎬 New TikTok — Bot Telegram de Génération Vidéo IA (LTX-Video)

Bot Telegram asynchrone et script CLI permettant de générer de courtes vidéos IA à partir d'un simple prompt texte, grâce au modèle de diffusion vidéo **Lightricks/LTX-Video** (Hugging Face `diffusers`).

## ✨ Fonctionnalités
- **Bot Telegram interactif (`telegram_bot.py`)** : reçoit un prompt texte, génère la vidéo `.mp4` en arrière-plan et la renvoie directement dans la discussion avant de nettoyer le fichier temporaire.
- **Mode CLI (`generate_video.py`)** : génération locale directe en ligne de commande.
- **Optimisation matérielle** : configuré en `bfloat16` pour fonctionner même sous contrainte GPU/CPU.

## 🚀 Démarrage
1. Créez un fichier `.env` contenant votre `TELEGRAM_TOKEN=...`.
2. Installez les dépendances (`install.ps1` ou `pip install -r requirements.txt`).
3. Lancez `start_bot.bat` ou `python telegram_bot.py`.

## 🛠️ Technologies utilisées
- **Python**, **PyTorch**, **Hugging Face Diffusers** (`LTXPipeline` / `Lightricks/LTX-Video`), `transformers`, `accelerate`
- **python-telegram-bot**, **imageio[ffmpeg]**, `python-dotenv`

## 👤 Auteur
Agent IA conçu et développé par **Coulibaly Massirima Aboubakar Patrick**

- 📧 Email : `massirima23@gmail.com`
- 🔗 LinkedIn : [Coulibaly Massirima Aboubakar Patrick](https://www.linkedin.com/in/massirima-aboubakar-patrick-coulibaly-0463b32bb/)
