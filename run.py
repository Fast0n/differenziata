import logging
import time
from datetime import date, timedelta
import holidays
import requests
import schedule
from pid.decorator import pidfile
from telegram.ext import Updater

from settings import TOKEN, url_api

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

logger = logging.getLogger(__name__)


REQUEST_TIMEOUT = 20


def get_config():
    """Scarica la configurazione (utenti, orari, calendario) dall'API."""
    response = requests.get(url_api, timeout=REQUEST_TIMEOUT)
    response.raise_for_status()
    return response.json()


def job(bot, time):
    # Un errore qui (rete, JSON, Telegram) non deve fermare lo scheduler
    try:
        send_reminders(bot, time)
    except Exception:
        logger.exception("Invio promemoria delle %s fallito", time)


def send_reminders(bot, time):
    logger.info("Controllo promemoria delle %s", time)
    addDayDebug=0
    # get present day and add one day
    EndDate = date.today() + timedelta(days=2 + addDayDebug)
    EndDateHoly = date.today() + timedelta(days=1 + addDayDebug)
    it_holidays = holidays.country_holidays('IT', subdiv='RC')

    if EndDate.weekday() != 0 and not EndDateHoly in it_holidays:
        
        json_data_array = get_config()

        # create the message to be sent on Telegram
        for json_data in json_data_array:
            waste = ''
            for json_data_data in json_data['data']:
                if json_data_data[EndDate.weekday()+1] == 0:
                    waste += f"{json_data['scheme_type'][json_data_data[1].capitalize()]}{json_data['scheme_bin'][json_data_data[1].capitalize()]}\n"

            message = f"*Buonasera { json_data['name']} 🌆*\n*E' arrivato il momento di portare fuori:*\n\n{waste} {json_data['desc']}"
            if time == json_data['time']:
                bot.send_message(chat_id=json_data['telegramid'], text=message,parse_mode="MarkdownV2")

                logger.info("Promemoria inviato a %s", json_data['name'])
            


@ pidfile(pidname='/tmp/differenziata.pid')
def main():
    print("--- Starting Differenziata ---")
    # Setup bot
    updater = Updater(TOKEN, use_context=True)

    

    # Orari di invio letti una volta all'avvio (senza duplicati)
    json_data_array = get_config()
    orari = sorted({json_data['time'] for json_data in json_data_array})

    for orario in orari:
        schedule.every().day.at(orario).do(job, updater.bot, orario)

    while True:        
        schedule.run_pending()
        time.sleep(30)  # wait 30 seconds

    


if __name__ == "__main__":
    main()
