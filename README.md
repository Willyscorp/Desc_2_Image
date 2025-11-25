# Desc_Image

Author: William

This project was created using a Copier template.

## Project Structure
- `data/` — raw, interim, and processed datasets
- `notebooks/` — Jupyter notebooks
- `src/` — source code
- `tests/` — test scripts
- `scripts/` — utility scripts
- Screenshots/

# Image captioning bot
Lightweight image-to-text captioning using ViT-GPT2. 

## Feature
- Fast & lightweight image captioning (`nlpconnect/vit-gpt2-image-captioning`)
- Telegram bot with image upload support
- Shared model loader to avoid duplication
- CPU-friendly (no GPU required)

# File Structure
src/
│── caption_model.py # model
│── telegram_bot.py

Main folder/
│── requirements.txt
│── README.md

Screenshots/
│── Telegram Screenshot 1
│── Telegram Screenshot 2
│── Telegram Screenshot 3

# Telegram Bot
1. Create a bot on Telegram

Open @BotFather
Run /newbot
Copy the bot token

2. Add token to the file telegram_bot.py

3. Run
- python src\telegram_bot.py

4. Model Used
	nlpconnect/vit-gpt2-image-captioning
	A transformer model combining:
	ViT (Vision Transformer) — Image encoding
	GPT-2 — Text generation

	This automatically handles:
		Preprocessing image
		Running ViT encoder
		Running GPT-2 decoder
		Returning caption text

	Quality of the caption: Mediocre
	Performance: Fast
	System config: 16 GB RAM

5. Dependencies
	requirements.txt
	
# Stremlit app to check the model performance locally

# File Structure
scripts/
│── streamlit_vit_gpt2.py #  Same as telegram bot. Model is same
│── streamlit_app.py # Used blip2-opt-2.7b model to test. It is computational heavy with 2.7b params however quality is very good. 4 bit quantization done before loading it in memory.

1. Run
- streamlit run scripts\streamlit_app.py # change the directory file
- streamlit run scripts\streamlit_vit_gpt2.py

# System Design Diagram for Telegram App
                ┌──────────────────────┐
                │      Telegram App    │
                └──────────┬───────────┘
                           │ Photo sent
                           ▼
                ┌──────────────────────┐
                │   Telegram Bot API   │
                └──────────┬───────────┘
                           │ getUpdates()
                           ▼
                ┌──────────────────────┐
                │  telegram_bot.py     │
                │ - Receives image     │
                │ - Downloads bytes    │
                └──────────┬───────────┘
                           │
                           ▼
                ┌──────────────────────┐
                │  caption_model.py    │
                │ - Loads ViT-GPT2     │
                │ - Generates caption  │
                └──────────┬───────────┘
                           │ Caption text
                           ▼
                ┌──────────────────────┐
                │   telegram_bot.py    │
                │ Sends caption reply  │
                └──────────────────────┘
