# Генератор шаблонов постов в стиле «Интерфейс» (v2).
# python3 make_v2.py  → пишет templates/v2/*.dc.html
import pathlib
ROOT = pathlib.Path(__file__).resolve().parents[1]
OUT = ROOT / 'templates/v2'

CSS = """
.wc{position:relative;width:1080px;height:1350px;overflow:hidden;background:#050608;color:#eaebeb;font-family:Inter,system-ui,sans-serif;box-sizing:border-box;padding:80px 80px 150px;display:flex;flex-direction:column}
.wc .main{position:relative;flex:1;display:flex;flex-direction:column;gap:28px;margin-top:56px;min-height:0}
.wc *{box-sizing:border-box;margin:0}
.wc .grid{position:absolute;inset:0;background-image:linear-gradient(#1c2430 1px,transparent 1px),linear-gradient(90deg,#1c2430 1px,transparent 1px);background-size:60px 60px;opacity:.35;-webkit-mask-image:linear-gradient(180deg,#000 0,transparent 55%)}
.wc .stripe{position:absolute;transform:rotate(30deg)}
.wc .px{position:absolute;width:24px;height:24px}
.wc .kick{position:relative;font:600 24px/1.2 Inter;letter-spacing:4px;text-transform:uppercase;color:#08b9fd}
.wc .h1{position:relative;margin-top:24px;width:820px;font:800 92px/.97 'Exo 2';letter-spacing:-1px;color:#fff}
.wc .h1 b{color:#08b9fd;font-weight:800}
.wc .win{position:relative;flex:1;display:flex;flex-direction:column;background:#0e1218;border:2px solid #1c2430;border-radius:12px;overflow:hidden}
.wc .bar{flex:none;height:56px;border-bottom:2px solid #1c2430;display:flex;align-items:center;gap:10px;padding:0 24px;font:500 24px Inter;color:#8b95a7}
.wc .bar i{width:14px;height:14px;border-radius:7px;background:#1c2430;display:block}
.wc .bar span{margin-left:16px}
.wc .bar em{margin-left:auto;font-style:normal;font:600 20px Inter;letter-spacing:2px;color:#8b95a7;border:2px solid #1c2430;border-radius:4px;padding:4px 10px}
.wc .n{font:800 60px/1 'Exo 2';color:#08b9fd}
.wc .t{font:700 34px/1.2 Inter;color:#fff}
.wc .s{font:400 26px/1.3 Inter;color:#8b95a7}
.wc .row{display:grid;align-items:center;gap:24px;padding:24px 0;border-bottom:2px solid #1c2430}
.wc .row:last-child{border-bottom:0}
.wc .track{height:10px;background:#1c2430;margin-top:14px}
.wc .fill{height:10px;background:linear-gradient(90deg,#0473f7,#08b9fd)}
.wc .tag{display:inline-block;font:700 24px Inter;padding:10px 18px;border-radius:4px}
.wc .cy{background:#08b9fd;color:#050608}
.wc .bl{background:#0473f7;color:#fff}
.wc .ol{border:2px solid #1c2430;color:#8b95a7}
.wc .foot{position:absolute;left:80px;right:80px;bottom:64px;display:flex;justify-content:space-between;align-items:center;font:500 26px Inter;color:#8b95a7}
.wc .foot b{color:#fff;font-weight:700}
.wc .note{font:500 24px Inter;color:#8b95a7}
"""

def px(x, y):
    cols = ['#12e0fd', '#08b9fd', '#0139a1', '#08b9fd', '#0139a1']
    pos = [(64, 0), (32, 32), (96, 32), (64, 64), (0, 64)]
    return ''.join(f'<div class="px" style="left:{x+a}px;top:{y+b}px;background:{c}"></div>' for (a, b), c in zip(pos, cols))

def page(title, kicker, h1, body, cta, h1_top=126, stripe='left'):
    deco = ('<div class="stripe" style="left:-260px;bottom:-420px;width:110px;height:1300px;background:#0139a1"></div>'
            '<div class="stripe" style="left:-120px;bottom:-460px;width:40px;height:1300px;background:linear-gradient(#0473f7,#08b9fd)"></div>'
            if stripe == 'left' else '' if stripe is None else
            '<div class="stripe" style="right:-250px;top:-500px;width:110px;height:1300px;background:#0139a1"></div>'
            '<div class="stripe" style="right:-120px;top:-520px;width:40px;height:1300px;background:linear-gradient(#0473f7,#08b9fd)"></div>')
    return f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><title>{title}</title></head><body>
<x-dc>
<helmet>
<link href="https://fonts.googleapis.com/css2?family=Exo+2:wght@700;800&amp;family=Inter:wght@400;500;600;700&amp;display=swap" rel="stylesheet">
</helmet>
<style>{CSS}</style>
<div class="wc">
<div class="grid"></div>{deco}{px(920, 72)}
<p class="kick">{kicker}</p>
<h1 class="h1">{h1}</h1>
<div class="main">{body}</div>
<div class="foot"><span>@itswebcore</span><b>{cta}</b></div>
</div>
</x-dc>
</body></html>
"""

def win(top, name, inner, tag='', grow=True):
    em = f'<em>{tag}</em>' if tag else ''
    g = '' if grow else 'flex:none;'
    return (f'<div class="win" style="{g}">'
            f'<div class="bar"><i></i><i></i><i></i><span>{name}</span>{em}</div>'
            f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;min-height:0">{inner}</div></div>')

P = {}

# 03.12 — бесплатный разбор
rows = ''
for i, (a, b, c) in enumerate([('Сайт', 'Заявка с телефона — 4 лишних шага', 72),
                                ('Google Ads', 'Бюджет уходит на «бесплатно» и «вакансии»', 41),
                                ('Заявки', 'Ответ через 6 часов', 28)], 1):
    rows += (f'<div class="row" style="grid-template-columns:90px 1fr 130px"><div class="n">0{i}</div>'
             f'<div><div class="t">{a}</div><div class="s" style="margin-top:6px">{b}</div>'
             f'<div class="track"><div class="fill" style="width:{c}%"></div></div></div>'
             f'<div style="font:700 42px Inter;color:#fff;text-align:right">{c}<span style="font-size:24px;color:#8b95a7">/100</span></div></div>')
rows += ('<div style="display:flex;justify-content:space-between;align-items:center;padding-top:28px">'
         '<div style="font:500 28px Inter;color:#eaebeb">Итог: 3–5 шагов, которые сделаешь сам</div>'
         '<span class="tag cy">ВИДЕО</span></div>')
P['w1-07_razbor'] = page('Бесплатный разбор', 'Оффер · 3 места · до 11.12',
    'Разберу твой маркетинг <b>бесплатно</b>',
    win(400, 'разбор · пример.md', f'<div style="padding:12px 40px 36px">{rows}</div>', 'ПРИМЕР'),
    'Напиши «РАЗБОР» в комментариях →')

# 04.12 — 3 цифры
calc = ''
for n, lab, f, v in [('01', 'Цена заявки', 'Расход ÷ заявки', '10 €'),
                     ('02', 'Стали клиентами', 'Каждая 4-я заявка', '1 из 4'),
                     ('03', 'Приносит клиент', 'Средний чек за всё время', '150 €')]:
    calc += (f'<div class="row" style="grid-template-columns:90px 1fr auto"><div class="n">{n}</div>'
             f'<div><div class="t">{lab}</div><div class="s" style="margin-top:6px">{f}</div></div>'
             f'<div style="font:800 64px \'Exo 2\';color:#fff">{v}</div></div>')
calc += ('<div style="margin-top:12px;padding:28px 32px;background:#050608;border:2px solid #1c2430;display:grid;grid-template-columns:1fr auto;gap:18px;align-items:center">'
         '<div><div class="s">Клиент обходится</div><div style="height:28px;width:27%;background:#0473f7;margin-top:10px"></div></div>'
         '<div style="font:800 48px \'Exo 2\';color:#fff">40 €</div>'
         '<div><div class="s">Клиент приносит</div><div style="height:28px;width:100%;background:linear-gradient(90deg,#0473f7,#08b9fd);margin-top:10px"></div></div>'
         '<div style="font:800 48px \'Exo 2\';color:#08b9fd">150 €</div></div>')
P['w2-1_3-cifry'] = page('3 цифры о рекламе', 'Promote · 3 цифры',
    'Реклама окупается? <b>Посчитай</b>',
    win(400, 'калькулятор · условный пример', f'<div style="padding:8px 40px 36px">{calc}</div>', 'ПРИМЕР'),
    'Разбор цифр — в Telegram')

# 05.12 — неделя блога
log = [('#8b95a7', '$ git log --week 01'), ('#08b9fd', '✓ 7 постов · 7 дней подряд'), ('', ''),
       ('#fff', '01  Писать каждый день сложнее,'), ('#fff', '    чем настроить рекламу'),
       ('#fff', '02  Конкретика > общие слова'), ('#fff', '03  Лучшие темы — ваши вопросы'), ('', ''),
       ('#8b95a7', '→ next: разборы и экраны'), ('#8b95a7', '        с реальной работой'), ('#12e0fd', '▍')]
code = ''.join(f'<div style="font:500 36px/1.5 ui-monospace,Menlo,monospace;color:{c or "#050608"};white-space:pre">{t or " "}</div>' for c, t in log)
P['w2-2_nedelya'] = page('Неделя блога', 'Кухня · неделя 01',
    'Неделя блога.<br><b>Что я понял</b>',
    win(400, 'terminal — itswebcore', f'<div style="padding:32px 40px">{code}</div>', 'WEEK 01'),
    'О чём писать дальше? Пиши ↓')

# 06.12 — где теряете клиентов (опрос)
opts = ''
for i, t in enumerate(['Не находят в Google и на картах', 'Заходят, но не оставляют заявку',
                       'Заявки есть, но долго отвечаем', 'Спросил цену и пропал'], 1):
    opts += (f'<div style="display:grid;grid-template-columns:64px 1fr;gap:20px;align-items:center;padding:20px 0">'
             f'<div style="width:64px;height:64px;border:3px solid #08b9fd;display:flex;align-items:center;justify-content:center;font:800 34px \'Exo 2\';color:#08b9fd">{i}</div>'
             f'<div><div class="t" style="font-size:32px">{t}</div><div class="track" style="height:12px"><div class="fill" style="width:0"></div></div></div></div>')
poll = (f'<div style="padding:28px 40px 32px"><div class="s" style="font-size:24px;letter-spacing:3px;font-weight:600">АНОНИМНЫЙ ОПРОС</div>'
        f'<div class="t" style="margin:10px 0 8px">Где ты теряешь больше всего?</div>{opts}'
        f'<div class="note" style="margin-top:10px">0 голосов · твой может быть первым</div></div>')
P['w2-3_gde-teryaem'] = page('Где теряете клиентов', 'Вопрос · твой бизнес',
    'Где ты теряешь <b>клиентов?</b>', win(400, 'опрос · @itswebcore', poll, 'ОПРОС'),
    'Ответь цифрой в комментариях →')

# 07.12 — Google Карты
mp = ('<div style="position:relative;height:190px;flex:none;background:#0a0e14;overflow:hidden">'
      '<div style="position:absolute;inset:0;background-image:linear-gradient(#1c2430 2px,transparent 2px),linear-gradient(90deg,#1c2430 2px,transparent 2px);background-size:90px 90px;transform:rotate(-12deg) scale(1.4)"></div>'
      '<div style="position:absolute;left:-40px;top:170px;width:1100px;height:26px;background:#1c2430;transform:rotate(-6deg)"></div>'
      '<div style="position:absolute;left:560px;top:-20px;width:22px;height:400px;background:#1c2430;transform:rotate(18deg)"></div>'
      '<div style="position:absolute;left:420px;top:70px;width:70px;height:70px;background:#0473f7;border-radius:50% 50% 50% 0;transform:rotate(-45deg)"></div>'
      '<div style="position:absolute;left:443px;top:93px;width:24px;height:24px;background:#fff;border-radius:50%"></div>'
      '<div style="position:absolute;left:180px;top:200px;width:30px;height:30px;background:#2a3340;border-radius:50% 50% 50% 0;transform:rotate(-45deg)"></div>'
      '<div style="position:absolute;left:760px;top:120px;width:30px;height:30px;background:#2a3340;border-radius:50% 50% 50% 0;transform:rotate(-45deg)"></div></div>')
chk = ''
for ok, a, b in [(1, 'Категория', '«Стоматологическая клиника», не «Компания»'), (1, 'Часы и телефон', 'Праздничные дни декабря'),
                 (0, 'Живые фото', 'Вход, зал, команда, работы'), (0, 'Ответы на отзывы', 'На все — и на плохие')]:
    box = ('<div style="width:40px;height:40px;background:#08b9fd;color:#050608;font:800 28px Inter;display:flex;align-items:center;justify-content:center">✓</div>'
           if ok else '<div style="width:40px;height:40px;border:3px solid #8b95a7"></div>')
    chk += f'<div class="row" style="grid-template-columns:40px 1fr;padding:18px 0">{box}<div><div class="t" style="font-size:30px">{a}</div><div class="s" style="font-size:24px">{b}</div></div></div>'
card = (f'{mp}<div style="padding:24px 40px 28px"><div style="display:flex;justify-content:space-between;align-items:baseline">'
        f'<div class="t">Твой бизнес</div><div style="font:600 26px Inter;color:#08b9fd">★ 4,8 · 37 отзывов</div></div>'
        f'<div class="s" style="font-size:24px;margin:4px 0 8px">Открыто до 19:00 · Позвонить · Маршрут</div>{chk}</div>')
P['w2-4_karty'] = page('Google Карты', 'Promote · Google Карты',
    'Клиенты <b>из Google Карт</b>', win(400, 'профиль · пример', card, 'ПРИМЕР'),
    'Проверь карточку сегодня →')

# 08.12 — конверсии
kpi = ('<div style="display:grid;grid-template-columns:1fr 1fr;gap:2px;background:#1c2430;border-bottom:2px solid #1c2430">'
       '<div style="background:#0e1218;padding:28px 40px"><div class="s">Клики</div><div style="font:800 84px/1.05 \'Exo 2\';color:#fff">1 240</div></div>'
       '<div style="background:#0e1218;padding:28px 40px"><div class="s">Конверсии</div><div style="font:800 84px/1.05 \'Exo 2\';color:#08b9fd">—</div></div></div>')
tbl = ''
for a, st in [('Отправка формы', 'Неактивно'), ('Клик по номеру', 'Не настроено'), ('WhatsApp / Telegram', 'Не настроено')]:
    tbl += (f'<div class="row" style="grid-template-columns:1fr auto;padding:22px 0"><div class="t" style="font-size:30px">{a}</div>'
            f'<span class="tag ol">{st}</span></div>')
conv = (f'{kpi}<div style="padding:16px 40px 8px"><div class="s" style="font-size:24px;letter-spacing:3px;font-weight:600;padding-top:10px">ЦЕЛИ → КОНВЕРСИИ</div>{tbl}</div>'
        '<div style="margin:0 40px 32px;padding:20px 24px;background:#0473f7;color:#fff;font:700 28px Inter">Реклама работает вслепую</div>')
P['w2-5_konversii'] = page('Конверсии в Google Ads', 'Promote · Google Ads',
    'Клик — <b>не клиент</b>', win(330, 'Google Ads · пример аккаунта', conv, 'ПРИМЕР'),
    'Как настроить — в Telegram')

# 09.12 — AI
def bubble(txt, me):
    st = ('margin-left:auto;background:#0473f7;color:#fff' if me else 'background:#050608;border:2px solid #1c2430;color:#eaebeb')
    return f'<div style="max-width:700px;{st};padding:18px 24px;font:500 28px/1.35 Inter">{txt}</div>'
heads = ('<div style="font:500 26px/1.6 Inter">'
         '<div style="color:#fff">1. Имплант за 1 день — без боли</div>'
         '<div style="color:#8b95a7;text-decoration:line-through">2. Лучшая клиника №1 в городе</div>'
         '<div style="color:#fff">3. Консультация бесплатно · Ботаника</div>'
         '<div style="color:#8b95a7">… ещё 12 вариантов</div></div>')
chat = (f'<div style="padding:28px 32px;display:flex;flex-direction:column;gap:18px">'
        f'{bubble("15 заголовков для рекламы стоматологии", True)}{bubble(heads, False)}'
        f'<div style="display:flex;gap:12px;flex-wrap:wrap"><span class="tag cy">✓ выбираю сам</span><span class="tag ol">✗ «№1» — неправда</span></div></div>')
cols = ('<div style="flex:none;display:grid;grid-template-columns:1fr 1fr;gap:24px">'
        '<div style="border-top:4px solid #08b9fd;padding-top:18px"><div class="t" style="font-size:30px">Помогает</div><div class="s" style="font-size:26px;margin-top:6px">черновики, код, структура</div></div>'
        '<div style="border-top:4px solid #8b95a7;padding-top:18px"><div class="t" style="font-size:30px">Не доверяю</div><div class="s" style="font-size:26px;margin-top:6px">цифры, тексты «как есть», данные клиентов</div></div></div>')
P['w2-6_ai'] = page('AI в работе', 'Кухня · AI',
    'AI — быстрый <b>стажёр</b>', win(290, 'чат с AI · пример', chat, 'ПРИМЕР') + cols,
    'А ты доверяешь AI? Пиши ↓')

# 10.12 — форма заявки
def fld(lbl, mark, star=False, h=64):
    s = '<span style="color:#08b9fd"> *</span>' if star else ''
    return (f'<div style="position:relative;margin-bottom:18px"><div style="font:600 22px Inter;color:#8b95a7;margin-bottom:6px">{lbl}{s}</div>'
            f'<div style="height:{h}px;border:2px solid #1c2430;background:#050608"></div>{mark}</div>')
def mk(n, x=-70, y=20):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;width:48px;height:48px;background:#08b9fd;color:#050608;font:800 28px \'Exo 2\';display:flex;align-items:center;justify-content:center">{n}</div>'
phone = ('<div style="position:relative;flex:none;width:420px;height:850px;border:3px solid #1c2430;border-radius:48px;background:#0e1218;padding:56px 30px 30px">'
         '<div style="position:absolute;left:150px;top:18px;width:120px;height:22px;border-radius:11px;background:#050608"></div>'
         '<div style="font:800 34px \'Exo 2\';color:#fff;margin-bottom:22px">Оставить заявку</div>'
         + fld('Имя', '') + fld('Телефон', '') + fld('E-mail', mk(2), True) + fld('Город', mk(1)) + fld('Откуда узнали', '') +
         '<div style="height:66px;background:#0473f7;color:#fff;font:700 26px Inter;display:flex;align-items:center;justify-content:center;margin-top:6px">Отправить</div>'
         '<div style="font:500 20px Inter;color:#8b95a7;margin-top:14px;text-align:center">нет WhatsApp / Telegram</div>'
         + mk(3, -70, 700) + '</div>')
lst = ''
for i, (a, b) in enumerate([('Больше 3 полей', 'Имя, телефон, комментарий'), ('Обязательный e-mail', 'Для звонка не нужен'),
                            ('Нет мессенджеров', 'Кнопки WhatsApp, Telegram'), ('Пусто после отправки', '«Перезвоним за 15 минут»'),
                            ('Заявки — на почту', 'Пусть падают в Telegram')], 1):
    lst += (f'<div style="display:grid;grid-template-columns:48px 1fr;gap:18px;padding:16px 0;border-bottom:2px solid #1c2430">'
            f'<div style="font:800 40px/1 \'Exo 2\';color:#08b9fd">{i}</div><div><div class="t" style="font-size:28px">{a}</div>'
            f'<div class="s" style="font-size:23px">{b}</div></div></div>')
P['w2-7_forma'] = page('5 ошибок в форме', 'Build · форма заявки',
    '5 ошибок <b>в форме заявки</b>', '<div style="display:flex;gap:70px;padding-left:70px">' + phone + f'<div style="width:400px">{lst}</div></div>',
    'Отправь заявку себе — засеки время', stripe=None)

if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    for k, v in P.items():
        (OUT / f'{k}.dc.html').write_text(v)
    print('\n'.join(P))
