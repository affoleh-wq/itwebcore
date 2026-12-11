# Шаблоны постов недель 3–4 (11–24.12.2026) в стиле «Интерфейс» (v2).
# python3 make_v3.py  → пишет templates/v2/w3-*.dc.html и w4-*.dc.html
import make_v2 as v2
from make_v2 import page, win, OUT

TITLES = ['Минус-слова', 'Заявки в Telegram', 'Откуда клиенты', 'Первый экран', 'Реклама в праздники',
          'Напоминания о записи', 'Отзывы в Google', 'Ремаркетинг', 'Простая CRM', 'Что автоматизировать',
          'Страница услуги', 'UTM-метки', 'AI-ассистент', 'План на январь']
for i, t in enumerate(TITLES):
    v2.ISSUE[t] = (str(15 + i), f'{11 + i:02d}.12')

Q = "'Exo 2'"
CHECK = ('<div style="width:40px;height:40px;border-radius:10px;background:#08b9fd;color:#050608;font:800 28px Inter;'
         'display:flex;align-items:center;justify-content:center">✓</div>')
EMPTY = '<div style="width:40px;height:40px;border-radius:10px;border:1.5px solid rgba(234,235,235,.3)"></div>'
CROSS = ('<div style="width:40px;height:40px;border-radius:10px;border:1.5px solid rgba(234,235,235,.3);color:#8b95a7;'
         'font:700 26px Inter;display:flex;align-items:center;justify-content:center">✕</div>')
LBL = 'font-size:24px;letter-spacing:3px;font-weight:600'


def checklist(items, pad='18px 0', ts=30, ss=24):
    out = ''
    for ok, a, b in items:
        box = {1: CHECK, 0: EMPTY, -1: CROSS}[ok]
        out += (f'<div class="row" style="grid-template-columns:40px 1fr;padding:{pad}">{box}<div>'
                f'<div class="t" style="font-size:{ts}px">{a}</div><div class="s" style="font-size:{ss}px">{b}</div></div></div>')
    return out


def poll(question, options):
    opts = ''
    for i, t in enumerate(options, 1):
        opts += (f'<div style="display:grid;grid-template-columns:64px 1fr;gap:20px;align-items:center;padding:20px 0">'
                 f'<div style="width:64px;height:64px;border-radius:16px;border:1.5px solid rgba(8,185,253,.6);background:rgba(8,185,253,.06);'
                 f'display:flex;align-items:center;justify-content:center;font:800 34px {Q};color:#08b9fd">{i}</div>'
                 f'<div><div class="t" style="font-size:32px">{t}</div><div class="track" style="height:12px"><div class="fill" style="width:0"></div></div></div></div>')
    return (f'<div style="padding:28px 40px 32px"><div class="s" style="{LBL}">АНОНИМНЫЙ ОПРОС</div>'
            f'<div class="t" style="margin:10px 0 8px">{question}</div>{opts}'
            f'<div class="note" style="margin-top:10px">Ответь цифрой в комментариях</div></div>')


def bubble(text, me=False, time=''):
    side = 'margin-left:auto;background:#0473f7;color:#fff;border-radius:22px 22px 6px 22px' if me else \
        'background:#1a2230;color:#eaebeb;border-radius:22px 22px 22px 6px'
    t = f'<div style="font:500 19px Inter;color:{"rgba(255,255,255,.7)" if me else "#8b95a7"};text-align:right;margin-top:8px">{time}</div>' if time else ''
    return f'<div style="max-width:720px;padding:20px 26px;font:400 27px/1.4 Inter;{side}">{text}{t}</div>'


def buttons(labels, accent=0):
    out = ''
    for i, l in enumerate(labels):
        st = 'background:#08b9fd;color:#050608;border:0' if i == accent else 'border:1.5px solid rgba(8,185,253,.5);color:#08b9fd'
        out += f'<div style="flex:1;text-align:center;padding:16px 10px;border-radius:14px;font:600 24px Inter;{st}">{l}</div>'
    return f'<div style="display:flex;gap:12px;max-width:820px">{out}</div>'


P = {}

# 11.12 — минус-слова
rows = ''
for q, c, ok in [('ремонт телефона кишинёв', '48', 1), ('ремонт телефона бесплатно', '31', -1),
                 ('ремонт телефона вакансии', '17', -1), ('как починить телефон своими руками', '22', -1),
                 ('замена экрана iphone цена', '36', 1)]:
    tag = '<span class="tag cy">Целевой</span>' if ok == 1 else '<span class="tag ol">→ минус</span>'
    col = '#fff' if ok == 1 else '#8b95a7'
    deco = '' if ok == 1 else 'text-decoration:line-through;text-decoration-color:rgba(234,235,235,.35);'
    rows += (f'<div class="row" style="grid-template-columns:1fr 70px 170px;padding:20px 0">'
             f'<div class="t" style="font-size:29px;color:{col};{deco}">{q}</div>'
             f'<div style="font:600 28px Inter;color:#8b95a7;text-align:right">{c}</div><div style="text-align:right">{tag}</div></div>')
head = (f'<div style="display:grid;grid-template-columns:1fr 70px 170px;padding:22px 0 10px;border-bottom:1px solid rgba(234,235,235,.08)">'
        f'<div class="s" style="{LBL}">ЗАПРОС</div><div class="s" style="{LBL};text-align:right">КЛИКИ</div><div></div></div>')
minus = ('<div style="margin-top:22px;padding:24px 28px;border-radius:16px;background:#050608;border:1px solid rgba(234,235,235,.10)">'
         f'<div class="s" style="{LBL}">МИНУС-СЛОВА · ВЕСЬ АККАУНТ</div><div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:14px">'
         + ''.join(f'<span class="tag bl">{w}</span>' for w in ['бесплатно', 'вакансии', 'своими руками', 'скачать']) + '</div></div>')
P['w3-1_minus-slova'] = page('Минус-слова', 'Promote · Google Ads',
    'Ты платишь за <b>«бесплатно»</b>',
    win(0, 'Google Ads · поисковые запросы', f'<div style="padding:0 40px">{head}{rows}{minus}</div>', 'ПРИМЕР'), '')

# 12.12 — заявки в Telegram
lead = ('<b style="font-weight:700">🔔 Новая заявка с сайта</b><br>'
        'Имя: Анна<br>Телефон: +373 600 00 000<br>Услуга: консультация<br>Страница: /uslugi<br>Источник: Google Ads')
chat = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:18px">'
        f'<div style="text-align:center"><span class="tag ol" style="font-size:20px">сегодня</span></div>'
        f'{bubble(lead, time="13:42")}{buttons(["📞 Позвонить", "✓ Взял в работу"], 1)}'
        f'{bubble("Взял, звоню 👍", me=True, time="13:44")}'
        f'<div class="note" style="margin-top:6px">Заявка дошла за 1 секунду · ответили через 2 минуты</div></div>')
P['w3-2_zayavki-telegram'] = page('Заявки в Telegram', 'Automate · заявки',
    'Заявка — сразу <b>в Telegram</b>', win(0, 'Telegram · бот заявок', chat, 'ПРИМЕР'), '')

# 13.12 — откуда клиенты (опрос)
P['w3-3_otkuda-klienty'] = page('Откуда клиенты', 'Вопрос · твой бизнес',
    'Откуда приходят <b>клиенты?</b>',
    win(0, 'опрос', poll('Откуда приходит больше всего?', ['Сарафан и знакомые', 'Google: поиск и карты',
                                                         'Instagram и Facebook', 'Честно — не знаю точно']), 'ОПРОС'), '')

# 14.12 — первый экран
def mk(n, x, y):
    return (f'<div style="position:absolute;left:{x}px;top:{y}px;width:48px;height:48px;border-radius:12px;background:#08b9fd;color:#050608;'
            f'font:800 28px {Q};display:flex;align-items:center;justify-content:center">{n}</div>')
phone = ('<div style="position:relative;flex:none;width:420px;height:850px;border:3px solid #1c2430;border-radius:48px;background:#0e1218;padding:60px 30px 30px">'
         '<div style="position:absolute;left:150px;top:18px;width:120px;height:22px;border-radius:11px;background:#050608"></div>'
         '<div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:34px"><div style="font:800 24px ' + Q + ';color:#fff">LOGO</div>'
         '<div style="width:36px;height:4px;background:#8b95a7;box-shadow:0 10px 0 #8b95a7,0 -10px 0 #8b95a7"></div></div>'
         '<div style="font:800 40px/1.08 ' + Q + ';color:#fff">Ремонт iPhone за 1 день</div>'
         '<div style="font:500 24px Inter;color:#8b95a7;margin-top:14px">📍 Кишинёв, Центр</div>'
         '<div style="height:76px;border-radius:14px;background:#0473f7;color:#fff;font:700 27px Inter;display:flex;align-items:center;justify-content:center;margin-top:38px">Узнать цену</div>'
         '<div style="height:70px;border-radius:14px;border:1.5px solid rgba(8,185,253,.5);color:#08b9fd;font:600 25px Inter;display:flex;align-items:center;justify-content:center;margin-top:14px">Написать в Telegram</div>'
         '<div style="margin-top:34px;font:600 25px Inter;color:#fff">★ 4,9 · Google</div><div style="font:400 22px Inter;color:#8b95a7;margin-top:6px">отзывы клиентов · 6 лет работы</div>'
         '<div style="position:absolute;left:30px;right:30px;bottom:30px;height:150px;border-radius:16px;background:linear-gradient(135deg,#1a2230,#0b0f16)"></div>'
         + mk(1, -70, 132) + mk(2, -70, 230) + mk(3, -70, 318) + mk(4, -70, 400) + mk(5, -70, 500) + '</div>')
lst = ''
for i, (a, b) in enumerate([('Что и для кого', 'Не «Добро пожаловать»'), ('Где работаешь', 'Город или район'),
                            ('Одна главная кнопка', '«Узнать цену», «Записаться»'), ('Мессенджер', 'WhatsApp или Telegram'),
                            ('Причина доверять', 'Рейтинг, отзывы, годы')], 1):
    lst += (f'<div style="display:grid;grid-template-columns:48px 1fr;gap:18px;padding:16px 0;border-bottom:1px solid rgba(234,235,235,.10)">'
            f'<div style="font:800 40px/1 {Q};color:#08b9fd">{i}</div><div><div class="t" style="font-size:28px">{a}</div>'
            f'<div class="s" style="font-size:23px">{b}</div></div></div>')
P['w3-4_pervyy-ekran'] = page('Первый экран', 'Build · первый экран',
    'Первый экран: <b>5 вещей</b>',
    '<div style="display:flex;gap:70px;padding-left:70px">' + phone + f'<div style="width:400px">{lst}</div></div>', '')

# 15.12 — реклама в праздники
days = ''
for d, lab, hot in [('24', 'чт', 0), ('25', 'пт', 1), ('31', 'чт', 0), ('01', 'пт', 1), ('02', 'сб', 0), ('07', 'чт', 1), ('08', 'пт', 1)]:
    st = 'background:#0473f7;color:#fff' if hot else 'background:#050608;color:#eaebeb;border:1px solid rgba(234,235,235,.10)'
    days += (f'<div style="flex:1;border-radius:14px;padding:14px 0;text-align:center;{st}"><div style="font:800 40px/1 {Q}">{d}</div>'
             f'<div style="font:500 19px Inter;opacity:.75;margin-top:6px">{lab}</div></div>')
cal = (f'<div style="padding:26px 40px 8px"><div class="s" style="{LBL}">ПРАЗДНИКИ В МОЛДОВЕ</div>'
       f'<div style="display:flex;gap:10px;margin-top:16px">{days}</div></div>')
chk = checklist([(1, 'Расписание показов', 'Закрыт — реклама на паузе'), (1, 'Часы в Google Картах', 'Особые часы на праздники'),
                 (0, 'Тексты объявлений', 'Сертификаты, доставка до 31.12'), (0, 'Бюджет на пиковые дни', 'Не кончается к обеду'),
                 (0, 'Кто отвечает на заявки', '31.12 и 1.01 тоже')], pad='15px 0', ts=29, ss=23)
P['w3-5_reklama-prazdniki'] = page('Реклама в праздники', 'Promote · декабрь',
    'Праздники: <b>проверь рекламу</b>', win(0, 'Google Ads · чек-лист', cal + f'<div style="padding:0 40px">{chk}</div>', 'ЧЕК-ЛИСТ'), '')

# 16.12 — напоминания о записи
chat = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:18px">'
        f'<div style="text-align:center"><span class="tag ol" style="font-size:20px">за 24 часа до визита</span></div>'
        f'{bubble("Здравствуйте, Анна! Напоминаем: <b style=\"font-weight:700\">завтра в 15:00</b> — стрижка.<br>Ждём вас?", time="15:00")}'
        f'{buttons(["✓ Приду", "Перенести", "Отменить"])}'
        f'{bubble("✓ Приду", me=True, time="15:07")}'
        f'{bubble("Отлично, ждём! За 2 часа пришлём адрес и схему проезда.", time="15:07")}'
        f'<div class="note" style="margin-top:6px">Отменили — время сразу освобождается</div></div>')
P['w3-6_napominaniya'] = page('Напоминания о записи', 'Automate · запись',
    'Бот напомнил. <b>Клиент пришёл</b>', win(0, 'бот записи', chat, 'ПРИМЕР'), '')

# 17.12 — отзывы в Google
msg = bubble('Спасибо, что выбрали нас! Если всё понравилось, оставьте, пожалуйста, отзыв — это займёт минуту 🙏<br>'
             '<span style="color:#08b9fd">g.page/r/…/review</span>', me=True, time='18:20')
stars = ('<div style="display:flex;align-items:center;gap:18px;padding:22px 26px;border-radius:16px;background:#050608;border:1px solid rgba(234,235,235,.10)">'
         '<div style="font:800 34px Inter;color:#08b9fd;letter-spacing:4px">★★★★★</div><div><div class="t" style="font-size:27px">Новый отзыв в Google</div>'
         '<div class="s" style="font-size:22px">Ответить сегодня</div></div></div>')
chk = checklist([(1, 'Прямая ссылка на отзыв', 'Кнопка «Попросить отзывы» в профиле'), (1, 'В тот же день', 'Пока впечатление свежее'),
                 (1, 'Ответ на каждый', 'И на плохие тоже'), (-1, 'Купленные отзывы', 'Google их удаляет')], pad='14px 0', ts=28, ss=22)
P['w3-7_otzyvy-google'] = page('Отзывы в Google', 'Promote · отзывы',
    'Как получить <b>отзывы в Google</b>',
    win(0, 'сообщение клиенту · шаблон', f'<div style="padding:28px 40px;display:flex;flex-direction:column;gap:18px">{msg}{stars}<div>{chk}</div></div>', 'ШАБЛОН'), '')

# 18.12 — ремаркетинг
fun = ''
for a, b, w, v in [('Зашли на сайт', 'Все посетители', 100, '1 000'), ('Смотрели услугу', 'Но не оставили заявку', 46, '460'),
                   ('Дошли до формы', 'И ушли', 12, '120'), ('Оставили заявку', 'Им рекламу не показываем', 3, '25')]:
    fun += (f'<div style="padding:18px 0;border-bottom:1px solid rgba(234,235,235,.08)"><div style="display:flex;justify-content:space-between;align-items:baseline">'
            f'<div><span class="t" style="font-size:30px">{a}</span> <span class="s" style="font-size:23px">· {b}</span></div>'
            f'<div style="font:800 40px {Q};color:#fff">{v}</div></div>'
            f'<div class="track" style="height:14px;border-radius:7px"><div class="fill" style="height:14px;width:{w}%"></div></div></div>')
back = ('<div style="margin-top:22px;padding:20px 24px;border-radius:14px;background:linear-gradient(90deg,#0473f7,#0a8ef9);color:#fff;font:700 28px Inter">'
        '↺ Догоняем рекламой: отзыв, ответ на вопрос, бонус</div>')
P['w4-1_remarketing'] = page('Ремаркетинг', 'Promote · ремаркетинг',
    'Зашёл и ушёл. <b>Верни его</b>', win(0, 'аудитории · условный пример', f'<div style="padding:10px 40px">{fun}{back}</div>', 'ПРИМЕР'), '')

# 19.12 — простая CRM
st = {'Новая': 'cy', 'В работе': 'bl', 'Клиент': 'bl', 'Отказ': 'ol'}
cols = 'grid-template-columns:110px 1fr 170px 170px'
tb = (f'<div style="display:grid;{cols};gap:14px;padding:20px 0 12px;border-bottom:1px solid rgba(234,235,235,.08)">'
      + ''.join(f'<div class="s" style="font-size:21px;letter-spacing:2px;font-weight:600">{h}</div>' for h in ['ДАТА', 'ИМЯ', 'ОТКУДА', 'СТАТУС']) + '</div>')
for d, n, src, s, why in [('14.12', 'Анна', 'Google', 'Клиент', ''), ('15.12', 'Игорь', 'Instagram', 'Отказ', 'дорого'),
                          ('16.12', 'Мария', 'Карты', 'В работе', ''), ('17.12', 'Олег', 'Знакомые', 'Клиент', ''),
                          ('18.12', 'Елена', 'Google', 'Новая', '')]:
    tag = f'<span class="tag {st[s]}" style="font-size:20px;padding:8px 14px">{s}</span>'
    w = f'<div class="s" style="font-size:20px;margin-top:4px">причина: {why}</div>' if why else ''
    tb += (f'<div style="display:grid;{cols};gap:14px;align-items:center;padding:18px 0;border-bottom:1px solid rgba(234,235,235,.08)">'
           f'<div style="font:500 24px Inter;color:#8b95a7">{d}</div><div><div class="t" style="font-size:28px">{n}</div>{w}</div>'
           f'<div style="font:500 25px Inter;color:#eaebeb">{src}</div><div>{tag}</div></div>')
bot = ('<div style="margin-top:20px;padding:18px 22px;border-radius:14px;background:#050608;border:1px solid rgba(234,235,235,.10);font:500 24px Inter;color:#eaebeb">'
       '🤖 Бот: заявка Елены без движения уже 1 час</div>')
P['w4-2_prostaya-crm'] = page('Простая CRM', 'Automate · CRM',
    'Простая CRM <b>вместо блокнота</b>', win(0, 'Google Таблица · заявки', f'<div style="padding:0 40px">{tb}{bot}</div>', 'ПРИМЕР'), '')

# 20.12 — что автоматизировать (опрос)
P['w4-3_chto-avtomatizirovat'] = page('Что автоматизировать', 'Вопрос · автоматизация',
    'Что отнимает <b>больше времени?</b>',
    win(0, 'опрос', poll('Какая рутина съедает день?', ['Одни и те же вопросы', 'Запись и напоминания',
                                                        'Заявки из мессенджеров в таблицу', 'Отчёты по рекламе']), 'ОПРОС'), '')

# 21.12 — одна услуга — одна страница
def col(title, sub, items, good):
    c = '#08b9fd' if good else '#8b95a7'
    border = 'border:1.5px solid rgba(8,185,253,.5)' if good else 'border:1px solid rgba(234,235,235,.10)'
    li = ''.join(f'<div style="display:flex;gap:12px;align-items:flex-start;padding:12px 0;font:500 25px/1.3 Inter;color:{"#fff" if good else "#8b95a7"}">'
                 f'<span style="color:{c};font-weight:700">{"✓" if good else "✕"}</span><span>{t}</span></div>' for t in items)
    return (f'<div style="flex:1;border-radius:18px;padding:24px 26px;background:#050608;{border}">'
            f'<div class="s" style="font-size:21px;letter-spacing:2px;font-weight:600;color:{c}">{sub}</div>'
            f'<div class="t" style="font-size:30px;margin:8px 0 10px;word-break:break-all">{title}</div>{li}</div>')
cmp_ = (f'<div style="padding:28px 40px;display:flex;flex-direction:column;gap:20px">'
        f'<div style="padding:18px 22px;border-radius:14px;background:rgba(255,255,255,.04);font:500 26px Inter;color:#eaebeb">'
        f'🔍 «чистка зубов цена»</div>'
        f'<div style="display:flex;gap:20px">'
        + col('/', 'ГЛАВНАЯ', ['Слайдер и «О нас»', '15 услуг сразу', 'Цену надо искать', 'Человек жмёт «назад»'], False)
        + col('/chistka-zubov', 'СТРАНИЦА УСЛУГИ', ['Заголовок = запрос', 'Цена «от»', 'Фото работ', 'Отзывы и 1 кнопка'], True)
        + '</div></div>')
P['w4-4_stranica-uslugi'] = page('Страница услуги', 'Build · посадочные',
    'Одна услуга — <b>одна страница</b>', win(0, 'куда ведёт реклама', cmp_, 'ПРИМЕР'), '')

# 22.12 — UTM-метки
url = ('<div style="padding:24px 26px;border-radius:14px;background:#050608;border:1px solid rgba(234,235,235,.10);'
       'font:500 29px/1.5 ui-monospace,Menlo,monospace;color:#8b95a7;word-break:break-all">'
       'твой-сайт/?<span style="color:#08b9fd">utm_source</span>=<span style="color:#fff">instagram</span>'
       '&amp;<span style="color:#08b9fd">utm_medium</span>=<span style="color:#fff">bio</span>'
       '&amp;<span style="color:#08b9fd">utm_campaign</span>=<span style="color:#fff">dekabr</span></div>')
parts = ''
for k, a, b in [('utm_source', 'Откуда', 'instagram · telegram · flyer'), ('utm_medium', 'Какой тип', 'bio · stories · qr'),
                ('utm_campaign', 'Какая акция', 'dekabr · skidka-10')]:
    parts += (f'<div class="row" style="grid-template-columns:250px 1fr;padding:20px 0">'
              f'<div style="font:600 26px ui-monospace,Menlo,monospace;color:#08b9fd">{k}</div>'
              f'<div><div class="t" style="font-size:30px">{a}</div><div class="s" style="font-size:24px">{b}</div></div></div>')
res = ('<div style="margin-top:16px;padding:20px 24px;border-radius:14px;background:linear-gradient(90deg,#0473f7,#0a8ef9);color:#fff;font:700 28px Inter">'
       'Заявка → источник виден в таблице</div>')
P['w4-5_utm-metki'] = page('UTM-метки', 'Promote · UTM-метки',
    'Откуда <b>пришёл клиент?</b>', win(0, 'ссылка с меткой', f'<div style="padding:30px 40px">{url}{parts}{res}</div>', 'ПРИМЕР'), '')

# 23.12 — AI-ассистент
chat = (f'<div style="padding:30px 40px;display:flex;flex-direction:column;gap:18px">'
        f'<div style="text-align:center"><span class="tag ol" style="font-size:20px">суббота, ночь</span></div>'
        f'{bubble("Сколько стоит чистка зубов? И есть время в субботу?", me=True, time="23:14")}'
        f'{bubble("Профессиональная чистка — от 600 лей, около часа. В субботу свободно в 11:00 и 14:30. Записать вас?", time="23:14")}'
        f'{buttons(["11:00", "14:30", "Позвать человека"])}'
        f'<div style="margin-top:8px;padding:18px 22px;border-radius:14px;background:#050608;border:1px solid rgba(234,235,235,.10);font:500 24px/1.4 Inter;color:#eaebeb">'
        f'Отвечает только по твоей базе: цены, адрес, часы. Не знает — зовёт администратора.</div></div>')
P['w4-6_ai-assistent'] = page('AI-ассистент', 'Automate · AI',
    'AI-ассистент <b>на частые вопросы</b>', win(0, 'ассистент · чат', chat, 'ПРИМЕР'), '')

# 24.12 — план на январь
chk = checklist([(0, 'Конверсии в Google Ads', 'Видеть заявки, а не клики'), (0, 'Сайт с телефона', 'Скорость, первый экран, форма'),
                 (0, 'Google Карты', 'Часы, фото, ответы на отзывы'), (0, 'Минус-слова', 'Раз в неделю первый месяц'),
                 (0, 'Заявки в Telegram + таблица', 'И источник каждого клиента')], pad='19px 0', ts=31, ss=24)
P['w4-7_plan-yanvar'] = page('План на январь', 'План · январь',
    'Январь: <b>5 дел для маркетинга</b>', win(0, 'план · январь 2027', f'<div style="padding:8px 40px">{chk}</div>', 'TO-DO'), '')

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for k, v in P.items():
        (OUT / f'{k}.dc.html').write_text(v)
    print('\n'.join(P))
