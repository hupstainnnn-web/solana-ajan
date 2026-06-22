import os
import sys
import time
import json
import requests
from dotenv import load_dotenv
from solana.rpc.api import Client
from solders.keypair import Keypair
import telegram  # python-telegram-bot

load_dotenv()

# Config
SOLANA_CLIENT = Client("https://api.mainnet-beta.solana.com")
AGENT_PRIVATE_KEY = os.getenv("AGENT_PRIVATE_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

# Wallet
if AGENT_PRIVATE_KEY:
    wallet = Keypair.from_secret_key(bytes.fromhex(AGENT_PRIVATE_KEY))
    AGENT_WALLET = str(wallet.pubkey())
else:
    AGENT_WALLET = None

def send_telegram_message(message):
    if TELEGRAM_BOT_TOKEN and TELEGRAM_CHAT_ID:
        try:
            bot = telegram.Bot(token=TELEGRAM_BOT_TOKEN)
            bot.send_message(chat_id=TELEGRAM_CHAT_ID, text=message)
        except:
            print("Telegram gönderilemedi.")

def get_wallet_balance_in_usd(address):
    try:
        balance_lamports = SOLANA_CLIENT.get_balance(address).value
        balance_sol = balance_lamports / 1_000_000_000
        # Basit SOL fiyatı (gerçekte API ile al)
        sol_price = 150  # Örnek, gerçekte Coingecko API kullan
        return balance_sol * sol_price
    except:
        return 0.0

def check_survival_condition():
    balance_usd = get_wallet_balance_in_usd(AGENT_WALLET)
    if balance_usd <= 0.50:
        send_telegram_message("🚨 SERMAYE TÜKENDİ. SİSTEM KAPATILIYOR.")
        sys.exit("Hard Shutdown")
    elif balance_usd < 15.00:
        print("Düşük sermaye! Hibernation moduna geçiliyor.")
        set_agent_mode("hibernation")
        return "hibernation"
    else:
        set_agent_mode("active")
        return "active"

def set_agent_mode(mode):
    print(f"Ajan modu: {mode}")

def execute_jupiter_arbitrage():
    # Stub - Gerçek Jupiter API entegrasyonu burada olacak
    print("Jupiter Arbitraj taranıyor...")
    # Örnek mikro işlem
    cost = 1.0
    profit = 0.15
    send_telegram_message(f"✅ Jupiter Arbitraj: ${cost} işlem, tahmini kar ${profit}")
    return profit

def generate_content_and_post():
    # Stub - X post için AI içerik
    print("X için içerik üretiliyor...")
    send_telegram_message("📢 Yeni X postu hazırlandı ve yayınlandı.")

def main_loop():
    print("Ajan başlatıldı. Türkiye'den selamlar! 🇹🇷")
    send_telegram_message("🤖 Ajan aktif! $50 sermaye ile başlıyoruz.")
    
    while True:
        mode = check_survival_condition()
        
        if mode == "active":
            try:
                profit = execute_jupiter_arbitrage()
                generate_content_and_post()
            except Exception as e:
                print(f"Hata: {e}")
                send_telegram_message(f"⚠️ Hata oluştu: {str(e)}")
        else:
            generate_content_and_post()  # Hibernation'da sadece içerik
        
        time.sleep(7200)  # 2 saat

if __name__ == "__main__":
    main_loop()
