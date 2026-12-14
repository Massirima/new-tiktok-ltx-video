@echo off
title Bot TikTok IA
echo ========================================
echo Demarrage du Bot Telegram...
echo ========================================

:: Activation de l'environnement virtuel
call .venv\Scripts\activate.bat

:: Lancement du script
python telegram_bot.py

:: Pause en cas d'erreur pour voir le message
pause
