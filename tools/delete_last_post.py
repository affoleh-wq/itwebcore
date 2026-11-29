"""Удаляет последний пост бота в канале.

Бот не умеет читать историю канала, поэтому отправляет служебное сообщение,
узнаёт его номер и удаляет его и предыдущие COUNT сообщений (по умолчанию 1).
"""
import json, os, urllib.request, urllib.parse, urllib.error
TOKEN = os.environ["TELEGRAM_BOT_TOKEN"]; CHAT = os.environ["TELEGRAM_CHAT_ID"]
COUNT = int(os.environ.get("COUNT") or 1)
API = f"https://api.telegram.org/bot{TOKEN}/"
def call(method, params):
    req = urllib.request.Request(API + method, data=urllib.parse.urlencode(params).encode())
    try:
        return json.load(urllib.request.urlopen(req))
    except urllib.error.HTTPError as e:
        return json.load(e)
probe = call("sendMessage", {"chat_id": CHAT, "text": "·", "disable_notification": "true"})
if not probe.get("ok"):
    raise SystemExit(f"Ошибка Telegram: {probe.get('description')}")
mid = probe["result"]["message_id"]
call("deleteMessage", {"chat_id": CHAT, "message_id": mid})
for m in range(mid - 1, mid - 1 - COUNT, -1):
    r = call("deleteMessage", {"chat_id": CHAT, "message_id": m})
    print(f"Сообщение {m}: {'удалено' if r.get('ok') else r.get('description')}")
