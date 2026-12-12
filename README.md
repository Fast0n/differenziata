# Differenziata

[![Donate](https://img.shields.io/badge/Donate-PayPal-blue?style=flat-square)](https://paypal.me/fast0n)

<kbd><img src='screen/screen_ardore.png' alt='Locride Ambiente' height='500'  /></kbd><kbd><img src='screen/screen_locrideambiente.png' alt='Locride Ambiente' height='500'  /></kbd>

Informazioni sulla raccolta differenziata di:
- Ardore (RC)
- Siderno (RC)

Questi canali Telegram non sono in alcun modo affiliati al:
- Comune di Ardore (RC)
- Comune di Siderno (RC)

# Ardore Differenziata
<a href='https://t.me/ArdoreDifferenziata'><img src='https://github.com/Fast0n/AFHSearchBot/raw/master/img/telegram_badge.png' alt='Available on Telegram' height='60' /></a>

# Siderno Differenziata
<a href='https://t.me/sidernodifferenziata'><img src='https://github.com/Fast0n/AFHSearchBot/raw/master/img/telegram_badge.png' alt='Available on Telegram' height='60' /></a>

------------------------------------------------------------------------------------
## Installazione

```bash
git clone https://github.com/Fast0n/differenziata.git
cd differenziata
cp settings_dist.py settings.py   # token del bot e URL dell'API di configurazione
poetry install
poetry run python run.py
```

Gli orari di invio vengono letti dall'API all'avvio; un errore durante un invio viene registrato nel log senza fermare il bot.
