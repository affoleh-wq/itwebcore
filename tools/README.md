# Инструменты

## render.py — картинки постов

```
cd tools && npm i @fontsource/exo-2 @fontsource/inter && pip install playwright
python3 render.py '[["../templates/week-01/Main.dc.html", "../out/post.png"]]'
```

Рендерит шаблон в PNG 1080×1350 со шрифтами Exo 2 и Inter и логотипами из `brand/logo/svg`.

## make_logo.py — векторный логотип

`python3 make_logo.py` пересобирает все SVG в `out/`.

## make_v2.py — шаблоны в стиле «Интерфейс»

С 03.12.2026 визуалы постов — заголовок + «экран» (отчёт, калькулятор, чат, опрос, форма). Данные на экранах — условный пример с пометкой «ПРИМЕР». В шапке — только надпись WEBCORE, без @, номеров и кнопок-призывов: призыв живёт в тексте поста.

```
cd tools && python3 make_v2.py      # пишет templates/v2/*.dc.html
python3 render.py '[["../templates/v2/w2-1_3-cifry.dc.html", "../out/post.png"]]'
```

## make_v3.py — шаблоны недель 3–4

`python3 make_v3.py` пишет `templates/v2/w3-*.dc.html` и `w4-*.dc.html` (посты 11–24.12.2026) на тех же стилях, что make_v2.

## make_v4.py — шаблоны недель 5–8

`python3 make_v4.py` пишет `templates/v2/w5-*.dc.html` … `w8-*.dc.html` (посты 08.01–04.02.2027, с рубрикой «Разбор» по пн и чт) на тех же стилях.
