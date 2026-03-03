import ptbot
import os
from pytimeparse import parse
from dotenv import load_dotenv


def reply(chat_id, question, bot):
    seconds = parse(question)
    message_id = bot.send_message(chat_id, "Запускаю таймер...")
    bot.create_countdown(
    seconds,
    lambda secs_left: notify_progress(secs_left, chat_id, message_id, seconds, bot)
    )
    bot.create_timer(seconds + 1, lambda: notify(chat_id, bot))


def notify_progress(secs_left, chat_id, message_id, last_seconds, bot):
    spent_seconds = last_seconds - secs_left
    progress_bar = render_progressbar(last_seconds, spent_seconds)
    text = f"Осталось секунд: {secs_left}\n`{progress_bar}`"
    bot.update_message(chat_id, message_id, text)


def notify(chat_id, bot):
    bot.send_message(chat_id, "Время вышло!")


def render_progressbar(
        total, iteration,
        prefix='', suffix='', length=30, fill='█', zfill='░'):
    iteration = min(total, iteration)
    percent = "{0:.1f}"
    percent = percent.format(100 * (iteration / float(total)))
    filled_length = int(length * iteration // total)
    pbar = fill * filled_length + zfill * (length - filled_length)
    return '{0} |{1}| {2}% {3}'.format(prefix, pbar, percent, suffix)


def main():
    load_dotenv()
    tg_token = os.environ['TG_TOKEN']

    bot = ptbot.Bot(tg_token)

    bot.reply_on_message(lambda chat_id, question: reply(chat_id, question, bot))
    bot.run_bot()


if __name__ == '__main__':
    main()
