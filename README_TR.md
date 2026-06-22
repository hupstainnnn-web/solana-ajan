# Türkiye $50 Ajan - Otonom Kripto Ajanı

## Kurulum

1. Dosyaları klasöre kopyala
2. `pip install -r requirements.txt`
3. `.env` dosyası oluştur:

```
AGENT_PRIVATE_KEY=senin_private_key_hex
OPENROUTER_API_KEY=ornek_key
TELEGRAM_BOT_TOKEN=bot_token
TELEGRAM_CHAT_ID=chat_id
```

4. `python wallet_setup.py` ile cüzdan oluştur (aşağıda)
5. SOL yükle
6. `python main_agent.py`

## Sunucu
- Render.com Free Tier veya Railway.app önerilir
- Veya yerel Raspberry Pi

## Uyarı
Private key'leri asla paylaşma!
Gerçek parayla başlamadan testnet'te dene.
