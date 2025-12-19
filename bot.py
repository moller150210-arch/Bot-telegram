import telegram
import os

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

bot = telegram.Bot(token=TOKEN)

MENSAGEM = """🔥 IPTV PREMIUM 🔥

✅ Qualidade estável
✅ Teste grátis disponível

👉 https://playy-on.netlify.app/
"""

IMAGEM_URL = "https://i.imgur.com/4M7IWwP.jpg"

bot.send_photo(
    chat_id=CHAT_ID,
    photo=IMAGEM_URL,
    caption=MENSAGEM
)
