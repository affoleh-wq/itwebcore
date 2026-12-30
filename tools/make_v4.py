# Шаблоны постов недель 5–8 (08.01–04.02.2027) в стиле «Интерфейс» (v2).
# python3 make_v4.py  → пишет templates/v2/w5-*.dc.html … w8-*.dc.html
import make_v2 as v2
from make_v2 import page, win, OUT
from make_v3 import checklist, poll, bubble, buttons, LBL, Q

SLUGS = ['w5-1_byudzhet', 'w5-2_rubrika-razbory', 'w5-3_chto-razobrat', 'w5-4_razbor-stomatologiya', 'w5-5_sootvetstvie',
         'w5-6_otvet-5-minut', 'w5-7_razbor-avtoservis',
         'w6-1_obyavlenie', 'w6-2_otchet-telegram', 'w6-3_cena-zayavki', 'w6-4_razbor-karty-salon', 'w6-5_ceny-na-sayte',
         'w6-6_otzyvy-na-sayte', 'w6-7_razbor-instagram',
         'w7-1_google-ili-meta', 'w7-2_kak-delayu-razbor', 'w7-3_skolko-zhdet', 'w7-4_razbor-lending', 'w7-5_geo',
         'w7-6_onlayn-zapis', 'w7-7_razbor-put-zayavki',
         'w8-1_otchet-mesyac', 'w8-2_povtornye', 'w8-3_razbory-fevral', 'w8-4_razbor-skorost', 'w8-5_spasibo',
         'w8-6_direkt-tablica', 'w8-7_itogi-razborov']
for i, s in enumerate(SLUGS):
    v2.ISSUE[s] = (str(29 + i), '')

BOX = 'border-radius:16px;background:#050608;border:1px solid rgba(234,235,235,.10)'
GRAD = 'border-radius:14px;background:linear-gradient(90deg,#0473f7,#0a8ef9);color:#fff;font:700 28px Inter'


def razbor(context, items, ts=28, ss=24, pad='17px 0'):
    """Карточка разбора: строка контекста и пары «проблема → как исправить»."""
    rows = ''
    for i, (bad, fix) in enumerate(items, 1):
        rows += (f'<div class="row" style="grid-template-columns:64px 1fr;gap:18px;align-items:start;padding:{pad}">'
                 f'<div class="n" style="font-size:44px">{i:02d}</div><div>'
                 f'<div class="t" style="font-size:{ts}px"><span style="color:#8b95a7;font-weight:700">✕</span> {bad}</div>'
                 f'<div style="font:500 {ss}px/1.35 Inter;color:#08b9fd;margin-top:6px">→ {fix}</div></div></div>')
    ctx = (f'<div style="margin:24px 0 6px;padding:16px 22px;{BOX};font:500 24px Inter;color:#eaebeb">{context}</div>'
           if context else '')
    return f'<div style="padding:0 40px">{ctx}{rows}</div>'


def kv(rows, big=False):
    out = ''
    for a, b, v in rows:
        vs = f"font:800 {54 if big else 40}px {Q};color:#fff"
        out += (f'<div class="row" style="grid-template-columns:1fr auto;padding:20px 0">'
                f'<div><div class="t" style="font-size:30px">{a}</div><div class="s" style="font-size:23px">{b}</div></div>'
                f'<div style="{vs}">{v}</div></div>')
    return out


def timeline(items):
    out = ''
    for t, a, b in items:
        out += (f'<div style="display:grid;grid-template-columns:130px 1fr;gap:22px;padding:16px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
                f'<div style="font:800 30px {Q};color:#08b9fd">{t}</div><div><div class="t" style="font-size:28px">{a}</div>'
                f'<div class="s" style="font-size:23px">{b}</div></div></div>')
    return out


P = {}

# ---------- Неделя 5 ----------
calc = kv([('Нужно клиентов', 'В месяц', '20'), ('Заявок на клиента', 'Каждая 3-я покупает', '× 3'),
           ('Нужно заявок', '20 × 3', '60'), ('Цена заявки', 'Своя цифра или первый месяц', '8 €')])
calc += (f'<div style="margin-top:20px;padding:24px 28px;{GRAD};display:flex;justify-content:space-between;align-items:center">'
         f'<span>Бюджет = 60 × 8 €</span><span style="font:800 46px {Q}">480 € / мес</span></div>'
         f'<div class="note" style="margin-top:16px">Клиент обходится в 24 € — меньше, чем приносит?</div>')
P['w5-1_byudzhet'] = page('w5-1_byudzhet', 'Promote · бюджет',
    'Сколько тратить <b>на рекламу?</b>', win(0, 'калькулятор бюджета', f'<div style="padding:10px 40px">{calc}</div>', 'ПРИМЕР'), '')

plan = ''
for d, niche, what in [('Пн 11.01', 'Стоматология', 'Сайт с телефона'), ('Чт 14.01', 'Автосервис', 'Реклама в Google'),
                       ('Пн 18.01', 'Салон красоты', 'Google Карты'), ('Чт 21.01', 'Кофейня', 'Instagram-профиль')]:
    plan += (f'<div class="row" style="grid-template-columns:150px 1fr auto;padding:20px 0">'
             f'<div style="font:600 24px Inter;color:#8b95a7">{d}</div><div class="t" style="font-size:31px">{niche}</div>'
             f'<span class="tag ol" style="font-size:21px">{what}</span></div>')
plan += (f'<div style="margin-top:18px;padding:20px 24px;{BOX};font:500 25px/1.4 Inter;color:#eaebeb">'
         'Собирательные примеры: типичные ошибки, без имён и чужих скриншотов. В каждом — как исправить самому.</div>')
P['w5-2_rubrika-razbory'] = page('w5-2_rubrika-razbory', 'Новое · рубрика',
    'Новая рубрика: <b>разборы</b>', win(0, 'разборы · январь', f'<div style="padding:10px 40px">{plan}</div>', 'ПН и ЧТ'), '')

P['w5-3_chto-razobrat'] = page('w5-3_chto-razobrat', 'Вопрос · твой бизнес',
    'Что починить <b>первым?</b>',
    win(0, 'опрос', poll('Одна вещь, которую исправишь сейчас', ['Сайт: заявку с телефона не оставить',
        'Реклама: деньги есть, заявок мало', 'Google Карты: профиль заброшен', 'Заявки: отвечаем долго']), 'ОПРОС'), '')

P['w5-4_razbor-stomatologiya'] = page('w5-4_razbor-stomatologiya', 'Разбор №1 · Build · сайт',
    'Сайт клиники <b>с&nbsp;телефона</b>',
    win(0, 'разбор · мобильная версия', razbor('📱 Загрузка 6 с · заявка в 7 полей · цен нет', [
        ('Слайдер «Добро пожаловать»', 'Что, где и кнопка «Записаться»'),
        ('Телефон — картинкой', 'Номер текстом, нажимается'),
        ('Цен нет', '«От …» для 5 главных услуг'),
        ('Форма на 7 полей', 'Имя, телефон, услуга'),
        ('Грузится 6 секунд', 'Сжать фото, убрать скрипты')]), 'ПРИМЕР'), '')

mt = ''
for kind, syn, shows, tag in [('Широкое', 'ремонт холодильников', '«холодильник купить», «вакансии мастер»', 'ol'),
                              ('Фразовое', '"ремонт холодильников"', '«срочный ремонт холодильников»', 'bl'),
                              ('Точное', '[ремонт холодильников]', 'только этот смысл', 'cy')]:
    mt += (f'<div style="padding:20px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
           f'<div style="display:flex;justify-content:space-between;align-items:center"><span class="tag {tag}">{kind}</span>'
           f'<span style="font:500 26px ui-monospace,Menlo,monospace;color:#fff">{syn}</span></div>'
           f'<div class="s" style="font-size:24px;margin-top:12px">Показы: {shows}</div></div>')
mt += (f'<div style="margin-top:18px;padding:20px 24px;{GRAD}">Старт с малым бюджетом: фразовое + точное</div>')
P['w5-5_sootvetstvie'] = page('w5-5_sootvetstvie', 'Promote · Google Ads',
    'Широкое <b>съедает бюджет</b>', win(0, 'Google Ads · типы соответствия', f'<div style="padding:6px 40px">{mt}</div>', 'ПРИМЕР'), '')

speed = ''
for a, b, w, hot in [('Ответил за 5 минут', 'Клиент ещё на связи', 100, 1), ('Через час', 'Уже пишет другим', 45, 0),
                     ('На следующий день', 'Выбрал того, кто ответил первым', 10, 0)]:
    col = '#fff' if hot else '#8b95a7'
    speed += (f'<div style="padding:18px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
              f'<div class="t" style="font-size:30px;color:{col}">{a}</div><div class="s" style="font-size:23px">{b}</div>'
              f'<div class="track" style="height:14px;border-radius:7px"><div class="fill" style="height:14px;width:{w}%"></div></div></div>')
auto = bubble('Спасибо, заявку получили 👍 Перезвоним в течение 15 минут. Пока — цены и адрес: …', time='10:05')
P['w5-6_otvet-5-minut'] = page('w5-6_otvet-5-minut', 'Automate · заявки',
    'Ответь <b>за&nbsp;5&nbsp;минут</b>',
    win(0, 'скорость ответа · условно', f'<div style="padding:10px 40px;display:flex;flex-direction:column;gap:18px"><div>{speed}</div>'
        f'<div class="s" style="{LBL}">АВТООТВЕТ ЗА СЕКУНДУ</div>{auto}</div>', 'ПРИМЕР'), '')

aud = ''
for a, b, ok in [('Кампании', 'Одна на все услуги', 0), ('Соответствие', 'Широкое, без минус-слов', 0),
                 ('Куда ведёт', 'На главную', 0), ('Конверсии', 'Не настроены', 0), ('Расписание', 'Показы 24/7', 0)]:
    aud += (f'<div class="row" style="grid-template-columns:1fr auto;padding:19px 0"><div><div class="t" style="font-size:30px">{a}</div>'
            f'<div class="s" style="font-size:23px">{b}</div></div><span class="tag ol">✕ исправить</span></div>')
aud += (f'<div style="margin-top:16px;padding:20px 24px;{GRAD}">Бюджет тот же — заявок больше</div>')
P['w5-7_razbor-avtoservis'] = page('w5-7_razbor-avtoservis', 'Разбор №2 · Promote · Google Ads',
    'Реклама <b>автосервиса</b>', win(0, 'Google Ads · аудит · 300 € / мес', f'<div style="padding:4px 40px">{aud}</div>', 'ПРИМЕР'), '')

# ---------- Неделя 6 ----------
ad = (f'<div style="padding:30px 34px;{BOX}">'
      '<div style="font:600 22px Inter;color:#eaebeb"><b>Реклама</b> · <span style="color:#8b95a7">tvoy-sayt.md/remont</span></div>'
      '<div style="font:500 36px/1.25 Inter;color:#6ea8ff;margin-top:12px">Ремонт стиральных машин | Выезд за 2 часа | Кишинёв и пригороды</div>'
      '<div style="font:400 25px/1.45 Inter;color:#c7ccd4;margin-top:12px">Позвоните или оставьте заявку — мастер перезвонит за 10 минут. Гарантия 6 месяцев.</div>'
      '<div style="display:flex;gap:22px;margin-top:16px;font:500 23px Inter;color:#6ea8ff"><span>Цены</span><span>Ремонт LG</span><span>Ремонт Samsung</span><span>📞 Позвонить</span></div></div>')
lg = ''
for i, (a, b) in enumerate([('Запрос', 'В первом заголовке'), ('Цифра', 'Только правда'), ('Где', 'Город, район'),
                            ('Что дальше', 'В описании'), ('Ресурсы', 'Телефон, ссылки, уточнения')], 1):
    lg += (f'<div style="display:grid;grid-template-columns:48px 1fr;gap:16px;padding:12px 0">'
           f'<div style="font:800 34px/1 {Q};color:#08b9fd">{i}</div><div><span class="t" style="font-size:27px">{a}</span> '
           f'<span class="s" style="font-size:23px">· {b}</span></div></div>')
P['w6-1_obyavlenie'] = page('w6-1_obyavlenie', 'Promote · объявления',
    'Объявление, <b>на которое</b> кликают',
    win(0, 'Google · поиск', f'<div style="padding:28px 40px">{ad}<div style="margin-top:18px">{lg}</div></div>', 'ПРИМЕР'), '')

rep = ('<b style="font-weight:700">📊 Реклама · неделя 11–17.01</b><br>Расход: 74 €<br>Заявки: 11 · цена заявки 6,7 €<br>'
       'К прошлой неделе: заявок +3, цена −1,2 €<br>⚠️ «ремонт бесплатно» — 9 € без заявок')
chat = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:18px">'
        f'<div style="text-align:center"><span class="tag ol" style="font-size:20px">понедельник, 9:00</span></div>'
        f'{bubble(rep, time="09:00")}{buttons(["Открыть отчёт", "→ в минус-слова"], 1)}'
        f'<div class="note" style="margin-top:6px">Цена заявки резко выросла — бот пишет сразу, не дожидаясь понедельника</div></div>')
P['w6-2_otchet-telegram'] = page('w6-2_otchet-telegram', 'Automate · отчёты',
    'Отчёт по рекламе<br><b>в&nbsp;Telegram</b>', win(0, 'Telegram · бот отчётов', chat, 'ПРИМЕР'), '')

P['w6-3_cena-zayavki'] = page('w6-3_cena-zayavki', 'Вопрос · реклама',
    'Сколько стоит <b>твоя заявка?</b>',
    win(0, 'опрос', poll('Цена одной заявки — ты её знаешь?', ['Точно, считаю каждый месяц', 'Примерно',
        'Знаю расход, но не число заявок', 'Не считаю']), 'ОПРОС'), '')

P['w6-4_razbor-karty-salon'] = page('w6-4_razbor-karty-salon', 'Разбор №3 · Google Карты',
    'Салон <b>в&nbsp;Google Картах</b>',
    win(0, 'профиль компании · аудит', razbor('📍 Салон красоты · ★ 4,6 · 12 отзывов без ответа', [
        ('Одна категория', 'Добавить: маникюр, брови, парикмахерская'),
        ('Часы не обновлялись с лета', 'Обычные и особые часы'),
        ('Фото трёхлетней давности', '5–10 свежих: работы, вход, интерьер'),
        ('Отзывы без ответа', 'Ответить на каждый, и на плохие'),
        ('Нет услуг и записи', 'Цены «от» и ссылка на запись')]), 'ПРИМЕР'), '')

pk = ''
for name, price, items, hot in [('Базовый', 'от 600', ['Чистка', 'Осмотр'], 0),
                                ('Стандарт', 'от 900', ['Чистка + полировка', 'Осмотр', 'Фторирование'], 1),
                                ('Всё включено', 'от 1 400', ['Всё из «Стандарт»', 'Снимок', 'Контроль через 6 мес'], 0)]:
    bd = 'border:1.5px solid #08b9fd' if hot else 'border:1px solid rgba(234,235,235,.12)'
    li = ''.join(f'<div style="font:500 22px/1.35 Inter;color:#c7ccd4;margin-top:8px">✓ {t}</div>' for t in items)
    pk += (f'<div style="flex:1;border-radius:18px;padding:24px 22px;background:#050608;{bd}">'
           f'<div class="s" style="font-size:21px;letter-spacing:2px;font-weight:600;color:{"#08b9fd" if hot else "#8b95a7"}">{name.upper()}</div>'
           f'<div style="font:800 40px {Q};color:#fff;margin:8px 0 2px">{price}</div><div class="s" style="font-size:20px">лей</div>{li}</div>')
cp = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:20px"><div style="display:flex;gap:14px">{pk}</div>'
      f'<div style="padding:18px 22px;{BOX};font:500 24px/1.4 Inter;color:#eaebeb">От чего зависит цена: 3–4 пункта простыми словами</div>'
      f'<div style="padding:20px 24px;{GRAD};text-align:center">Записаться</div></div>')
P['w6-5_ceny-na-sayte'] = page('w6-5_ceny-na-sayte', 'Build · цены',
    'Цены на сайте: <b>писать?</b>', win(0, 'сайт · блок цен', cp, 'ПРИМЕР'), '')

rv = ''
for nm, when, txt in [('Клиент 1', '2 недели назад', 'Поставили пломбу за час, без боли. Перезвонили на следующий день, спросили, как я.'),
                      ('Клиент 2', 'месяц назад', 'Записался вечером через сайт, утром уже был на приёме.')]:
    rv += (f'<div style="padding:22px 24px;{BOX}"><div style="display:flex;justify-content:space-between;align-items:center">'
           f'<div class="t" style="font-size:26px">{nm}</div><div style="font:700 22px Inter;color:#08b9fd;letter-spacing:3px">★★★★★</div></div>'
           f'<div class="s" style="font-size:20px;margin-top:2px">{when} · Google</div>'
           f'<div style="font:400 24px/1.4 Inter;color:#eaebeb;margin-top:12px">{txt}</div></div>')
chk = checklist([(1, 'Настоящие отзывы из Google', 'С именем, датой и звёздами'), (1, 'Ссылка «Все отзывы»', 'Можно проверить'),
                 (-1, 'Придуманные и купленные', 'Google удаляет, клиенты замечают')], pad='12px 0', ts=27, ss=22)
P['w6-6_otzyvy-na-sayte'] = page('w6-6_otzyvy-na-sayte', 'Build · доверие',
    'Отзывы, <b>которым верят</b>',
    win(0, 'сайт · блок отзывов', f'<div style="padding:28px 40px;display:flex;flex-direction:column;gap:14px">{rv}<div>{chk}</div></div>', 'ШАБЛОН'), '')

P['w6-7_razbor-instagram'] = page('w6-7_razbor-instagram', 'Разбор №4 · Instagram',
    'Instagram <b>кофейни</b>',
    win(0, 'профиль · аудит', razbor('☕ 2 000 подписчиков · красивая лента · заказов мало', [
        ('В имени только название', '«Название · кофейня и торты на заказ»'),
        ('В описании — цитата', 'Что, где, часы, как заказать'),
        ('Ссылка на главную', 'Сразу на заказ или в WhatsApp'),
        ('Нет актуального', 'Меню · Торты · Как заказать · Отзывы'),
        ('Ответ в директ на другой день', 'Быстрые ответы и автоответ')]), 'ПРИМЕР'), '')

# ---------- Неделя 7 ----------
def col(title, sub, items, accent):
    li = ''.join(f'<div style="padding:10px 0;font:500 25px/1.3 Inter;color:#eaebeb">• {t}</div>' for t in items)
    return (f'<div style="flex:1;border-radius:18px;padding:26px 26px;background:#050608;border:1.5px solid {accent}">'
            f'<div class="t" style="font-size:34px">{title}</div><div class="s" style="font-size:23px;margin:6px 0 12px">{sub}</div>{li}</div>')
gm = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:20px"><div style="display:flex;gap:18px">'
      + col('Google', 'Человек уже ищет', ['Ремонт, срочные услуги', 'Медицина, юристы', 'Отвечаешь на спрос'], 'rgba(8,185,253,.6)')
      + col('Instagram, Facebook', 'Не ищет, но захочет', ['Торты, одежда, интерьер', 'Салоны, курсы', 'Создаёшь спрос'], 'rgba(4,115,247,.6)')
      + f'</div><div style="padding:20px 24px;{BOX};font:500 25px/1.4 Inter;color:#eaebeb">'
        '🔍 Набери свою услугу в Google. Есть подсказки и чужая реклама — значит, ищут.</div>'
        f'<div style="padding:20px 24px;{GRAD}">Мало бюджета — один канал, не оба</div></div>')
P['w7-1_google-ili-meta'] = page('w7-1_google-ili-meta', 'Promote · каналы',
    'Google или <b>Instagram?</b>', win(0, 'куда давать рекламу', gm, 'СРАВНЕНИЕ'), '')

tl = timeline([('0–5', 'Ищу как клиент', 'Google по услуге и району, карты'), ('5–15', 'Сайт с телефона', 'Понятно ли за 5 секунд'),
               ('15–20', 'Оставляю заявку', 'Засекаю, когда ответят'), ('20–25', 'Смотрю рекламу', 'Запросы и куда ведёт'),
               ('25–30', 'Пишу 3 проблемы', 'Не 20 — три, на неделю')])
P['w7-2_kak-delayu-razbor'] = page('w7-2_kak-delayu-razbor', 'Кухня · как я работаю',
    'Разбор <b>за&nbsp;30&nbsp;минут</b>', win(0, 'мой порядок · минуты', f'<div style="padding:10px 40px">{tl}</div>', 'ЧЕК-ЛИСТ'), '')

P['w7-3_skolko-zhdet'] = page('w7-3_skolko-zhdet', 'Вопрос · заявки',
    'Как быстро <b>ты отвечаешь?</b>',
    win(0, 'опрос', poll('Клиент написал. Ответ приходит…', ['До 15 минут', 'В течение часа', 'В тот же день',
                                                           'Бывает, на следующий']), 'ОПРОС'), '')

P['w7-4_razbor-lending'] = page('w7-4_razbor-lending', 'Разбор №5 · Build · лендинг',
    'Лендинг <b>курсов</b>',
    win(0, 'лендинг · аудит', razbor('🎓 Курсы английского · трафик есть · записей мало', [
        ('«Английский — ключ к успеху»', 'Для кого, сколько, какой формат'),
        ('Нет даты старта', 'Ближайшие группы и дни'),
        ('Цена «по запросу»', 'Цена за месяц или курс'),
        ('«Оставить заявку» — и что?', '«Записаться на пробный урок»'),
        ('Ни одного живого человека', 'Преподаватель и отзывы из Google')]), 'ПРИМЕР'), '')

opt = ''
for on, a, b in [(0, 'Присутствие или интерес', 'Может показаться кому угодно'), (1, 'Присутствие', 'Кто находится или регулярно бывает тут')]:
    dot = ('<div style="width:34px;height:34px;border-radius:17px;border:2px solid #08b9fd;display:flex;align-items:center;justify-content:center">'
           '<div style="width:18px;height:18px;border-radius:9px;background:#08b9fd"></div></div>') if on else \
          '<div style="width:34px;height:34px;border-radius:17px;border:2px solid rgba(234,235,235,.3)"></div>'
    opt += (f'<div class="row" style="grid-template-columns:34px 1fr;padding:18px 0">{dot}<div>'
            f'<div class="t" style="font-size:29px">{a}</div><div class="s" style="font-size:23px">{b}</div></div></div>')
chk = checklist([(1, 'Радиус вокруг точки', 'Если клиенты приходят к тебе'), (1, 'Отчёт «Местоположения»', 'Откуда реально клики'),
                 (1, 'Расписание показов', 'Когда берёте трубку'), (1, 'Языки', 'Русский и румынский')], pad='12px 0', ts=27, ss=22)
P['w7-5_geo'] = page('w7-5_geo', 'Promote · Google Ads',
    'Реклама <b>для&nbsp;своего города</b>',
    win(0, 'Местоположения → Параметры', f'<div style="padding:10px 40px">{opt}<div style="margin-top:8px">{chk}</div></div>', 'ПРИМЕР'), '')

slots = ''
for t, busy in [('10:00', 1), ('11:00', 1), ('12:30', 0), ('14:00', 0), ('15:30', 1), ('17:00', 0)]:
    st = 'border:1px solid rgba(234,235,235,.10);color:#4b5563;text-decoration:line-through' if busy else 'border:1.5px solid #08b9fd;color:#08b9fd'
    slots += f'<div style="padding:18px 0;border-radius:14px;text-align:center;font:700 28px Inter;{st}">{t}</div>'
bk = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:20px">'
      f'<div class="s" style="{LBL}">СУББОТА, 30 ЯНВАРЯ · СТРИЖКА</div>'
      f'<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:12px">{slots}</div>'
      f'<div style="padding:20px 24px;{GRAD};text-align:center">Записаться на 14:00</div>'
      f'<div style="padding:18px 22px;{BOX};font:500 24px/1.4 Inter;color:#eaebeb">'
      '🔔 Напоминание за день · все записи в одном календаре</div>'
      f'<div class="note">Вместо 10 сообщений — 2 нажатия</div></div>')
P['w7-6_onlayn-zapis'] = page('w7-6_onlayn-zapis', 'Automate · запись',
    'Онлайн-запись <b>вместо переписки</b>', win(0, 'запись · свободное время', bk, 'ПРИМЕР'), '')

tl = timeline([('10:05', 'Заявка ушла на почту', '→ сразу в Telegram'), ('18:30', 'Менеджер увидел', '→ автоответ, ответ за 15 мин'),
               ('18:35', 'Не взял трубку — всё', '→ 2–3 попытки и мессенджер'), ('+7 дн.', 'Заявку никто не помнит', '→ таблица со статусом'),
               ('?', 'Откуда клиент — неизвестно', '→ источник в таблице')])
P['w7-7_razbor-put-zayavki'] = page('w7-7_razbor-put-zayavki', 'Разбор №6 · Automate · заявки',
    'Путь <b>одной заявки</b>', win(0, 'заявка · установка кондиционеров', f'<div style="padding:10px 40px">{tl}</div>', 'ПРИМЕР'), '')

# ---------- Неделя 8 ----------
cols = 'grid-template-columns:1fr 150px 150px'
mt = (f'<div style="display:grid;{cols};padding:22px 0 10px;border-bottom:1px solid rgba(234,235,235,.08)">'
      f'<div class="s" style="{LBL}">ЦИФРА</div><div class="s" style="{LBL};text-align:right">ДЕК</div><div class="s" style="{LBL};text-align:right;color:#08b9fd">ЯНВ</div></div>')
for a, b, d, j in [('Расход', '', '300 €', '320 €'), ('Заявки', 'и звонки, и мессенджеры', '30', '40'),
                   ('Цена заявки', 'расход ÷ заявки', '10 €', '8 €'), ('Клиенты', 'купили', '9', '13'),
                   ('Цена клиента', 'расход ÷ клиенты', '33 €', '25 €')]:
    mt += (f'<div style="display:grid;{cols};align-items:center;padding:19px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
           f'<div><div class="t" style="font-size:29px">{a}</div>' + (f'<div class="s" style="font-size:21px">{b}</div>' if b else '') + '</div>'
           f'<div style="font:600 30px Inter;color:#8b95a7;text-align:right">{d}</div>'
           f'<div style="font:800 34px {Q};color:#fff;text-align:right">{j}</div></div>')
P['w8-1_otchet-mesyac'] = page('w8-1_otchet-mesyac', 'Promote · отчёт',
    'Месяц прошёл: <b>5&nbsp;цифр</b>', win(0, 'Google Таблица · итоги месяца', f'<div style="padding:0 40px">{mt}</div>', 'ПРИМЕР'), '')

cyc = ''
for e, a, b in [('🦷', 'Стоматология', 'чистка через 6 месяцев'), ('🚗', 'Автосервис', 'масло через полгода'),
                ('💇', 'Салон', 'стрижка через 5–6 недель'), ('🐾', 'Груминг', 'через 2 месяца')]:
    cyc += (f'<div class="row" style="grid-template-columns:50px 1fr;padding:14px 0"><div style="font-size:34px">{e}</div>'
            f'<div><span class="t" style="font-size:28px">{a}</span> <span class="s" style="font-size:23px">· {b}</span></div></div>')
msg = bubble('Мария, прошло 6 недель со стрижки ✂️ Есть окна в пятницу и субботу — записать?', time='12:00')
P['w8-2_povtornye'] = page('w8-2_povtornye', 'Automate · повторные',
    'Клиент вернётся, <b>если напомнить</b>',
    win(0, 'бот · напоминания', f'<div style="padding:16px 40px;display:flex;flex-direction:column;gap:16px"><div>{cyc}</div>{msg}'
        f'{buttons(["Пятница", "Суббота", "Не сейчас"])}</div>', 'ПРИМЕР'), '')

P['w8-3_razbory-fevral'] = page('w8-3_razbory-fevral', 'Вопрос · разборы',
    'Что разобрать <b>в&nbsp;феврале?</b>',
    win(0, 'опрос', poll('Выбери нишу', ['Ремонт и стройка', 'Медицина и красота', 'Еда: кафе, доставка, торты',
                                         'Обучение и курсы']), 'ОПРОС'), '')

gauge = (f'<div style="margin:26px 0 4px;display:flex;align-items:center;gap:28px;padding:22px 26px;{BOX}">'
         '<div style="width:120px;height:120px;border-radius:60px;border:10px solid #e5484d;border-right-color:rgba(234,235,235,.1);'
         f'border-bottom-color:rgba(234,235,235,.1);display:flex;align-items:center;justify-content:center;font:800 44px {Q};color:#e5484d">28</div>'
         '<div><div class="t" style="font-size:30px">PageSpeed · мобильные</div><div class="s" style="font-size:23px">Интернет-магазин одежды</div></div></div>')
P['w8-4_razbor-skorost'] = page('w8-4_razbor-skorost', 'Разбор №7 · Build · скорость',
    'Медленный <b>магазин</b>',
    win(0, 'PageSpeed Insights · аудит', f'<div style="padding:0 40px">{gauge}</div>' + razbor('', [
        ('Фото по 3–4 МБ', 'Сжать, WebP, меньше на телефоне'),
        ('Слайдер из 8 баннеров', 'Один баннер'),
        ('20 плагинов и скриптов', 'Убрать всё лишнее'),
        ('Шрифты с трёх сервисов', 'Один шрифт, два начертания'),
        ('Нет кеширования', 'Кеш на сайте или хостинге')], ts=27, ss=23, pad='13px 0'), 'ПРИМЕР'), '')

ty = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:16px">'
      f'<div style="padding:26px 28px;{BOX}"><div style="font:800 44px {Q};color:#fff">Спасибо, Анна!</div>'
      '<div style="font:500 26px/1.4 Inter;color:#eaebeb;margin-top:10px">Перезвоним в течение 15 минут в рабочее время.</div></div>'
      + buttons(['Написать в Telegram', 'Цены', 'Как подготовиться'], 0)
      + '<div style="margin-top:6px">' + checklist([(1, 'Что будет дальше', 'Когда и как свяжемся'), (1, 'Мессенджер', 'Если не хочет ждать'),
                                                     (1, 'Код конверсии', 'Google Ads и Meta'), (1, 'Адрес /spasibo', 'Заявки видны в Analytics')],
                                                    pad='12px 0', ts=27, ss=22) + '</div></div>')
P['w8-5_spasibo'] = page('w8-5_spasibo', 'Build · после заявки',
    'Страница <b>«Спасибо»</b>', win(0, 'tvoy-sayt.md/spasibo', ty, 'ПРИМЕР'), '')

src = {'Сайт': 'cy', 'Instagram': 'bl', 'WhatsApp': 'bl', 'Звонок': 'ol'}
cols = 'grid-template-columns:100px 1fr 190px 170px'
tb = (f'<div style="display:grid;{cols};gap:14px;padding:20px 0 12px;border-bottom:1px solid rgba(234,235,235,.08)">'
      + ''.join(f'<div class="s" style="font-size:21px;letter-spacing:2px;font-weight:600">{h}</div>' for h in ['ДАТА', 'ИМЯ', 'ОТКУДА', 'СТАТУС']) + '</div>')
for d, n, s, stt in [('01.02', 'Анна', 'Сайт', 'Клиент'), ('01.02', 'Игорь', 'Instagram', 'В работе'),
                     ('02.02', 'Мария', 'WhatsApp', 'Новая'), ('02.02', 'Олег', 'Звонок', 'Клиент'), ('03.02', 'Елена', 'Instagram', 'Новая')]:
    tb += (f'<div style="display:grid;{cols};gap:14px;align-items:center;padding:17px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
           f'<div style="font:500 23px Inter;color:#8b95a7">{d}</div><div class="t" style="font-size:28px">{n}</div>'
           f'<div><span class="tag {src[s]}" style="font-size:20px;padding:8px 14px">{s}</span></div>'
           f'<div style="font:500 24px Inter;color:#eaebeb">{stt}</div></div>')
tb += (f'<div style="margin-top:18px;padding:18px 22px;{BOX};font:500 24px Inter;color:#eaebeb">'
       '🤖 Неделя: сайт 6 · Instagram 5 · WhatsApp 3 · без ответа 1</div>')
P['w8-6_direkt-tablica'] = page('w8-6_direkt-tablica', 'Automate · заявки',
    'Все заявки — <b>в&nbsp;одном месте</b>', win(0, 'Google Таблица · заявки', f'<div style="padding:0 40px">{tb}</div>', 'ПРИМЕР'), '')

chk = checklist([(0, 'Непонятно, что это и где', 'Первый экран, описание, заголовок'), (0, 'Нет цены', 'Ни «от», ни пакетов'),
                 (0, 'Реклама ведёт не туда', 'Главная вместо страницы услуги'), (0, 'Заявку не видят часами', 'Почта вместо Telegram'),
                 (0, 'Никто не считает', 'Ни конверсий, ни таблицы')], pad='19px 0', ts=31, ss=24)
P['w8-7_itogi-razborov'] = page('w8-7_itogi-razborov', 'Разбор №8 · итоги',
    '5 ошибок <b>почти у&nbsp;всех</b>', win(0, 'итоги разборов · январь', f'<div style="padding:8px 40px">{chk}</div>', 'ЧЕК-ЛИСТ'), '')

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for k, v in P.items():
        (OUT / f'{k}.dc.html').write_text(v)
    print('\n'.join(P))
