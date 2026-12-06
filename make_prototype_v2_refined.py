# -*- coding: utf-8 -*-
"""Уточнённый прототип: те же смыслы, стрелки не пересекают текст."""
from PIL import Image, ImageDraw, ImageFont

W, H = 2400, 1140
BG = (246, 244, 241)
INK = (32, 36, 44)
MUTED = (90, 96, 108)
LINE = (214, 208, 200)
WHITE = (255, 255, 255)
BLUE = (27, 74, 130)
BLUE_SOFT = (232, 240, 248)
GREEN = (22, 107, 74)
GREEN_SOFT = (232, 245, 238)
AMBER = (140, 84, 22)
AMBER_SOFT = (252, 244, 230)
ARROW = (72, 78, 90)

regular = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
regular_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 16)
small = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
tiny = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 14)
title_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)
card_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 22)
label_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 16)
role_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 16)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def wrap(text, font, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def shadow_round(xy, radius, fill, outline, width=2):
    x1, y1, x2, y2 = xy
    d.rounded_rectangle((x1 + 4, y1 + 6, x2 + 4, y2 + 6), radius=radius, fill=(226, 221, 214))
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def center(x, y, w, text, font, fill):
    tw = d.textlength(text, font=font)
    d.text((x + (w - tw) / 2, y), text, font=font, fill=fill)


def h_arrow(x1, x2, y, label):
    mid = (x1 + x2) / 2
    tw = d.textlength(label, font=label_f)
    d.text((mid - tw / 2, y - 28), label, font=label_f, fill=ARROW)
    d.line((x1, y, x2 - 14, y), fill=ARROW, width=3)
    d.polygon([(x2 - 16, y - 7), (x2, y), (x2 - 16, y + 7)], fill=ARROW)


def v_arrow(x, y1, y2):
    d.line((x, y1, x, y2 - 12), fill=ARROW, width=3)
    d.polygon([(x - 7, y2 - 14), (x, y2), (x + 7, y2 - 14)], fill=ARROW)


d.text((80, 36), "Уточнённый прототип: учёт и выдача оборудования  ·  студия «Фокус»", font=title_f, fill=INK)
d.text(
    (80, 86),
    "Основной сценарий по сведениям заказчика: заявка  →  выдача  →  возврат. Роли: сотрудник и кладовщик.",
    font=regular,
    fill=MUTED,
)

MARGIN = 70
GAP = 150
CW = 640
TOP = 150
CH = 400
xs = [MARGIN, MARGIN + CW + GAP, MARGIN + 2 * (CW + GAP)]

top_cards = [
    {
        "title": "1.  Список устройств",
        "role": "Пользователь: сотрудник",
        "tone": "blue",
        "lines": [
            "Открывает список устройств.",
            "Видит статус: «исправно, на складе», «выдано» или «карантин».",
            "Видит ответственного и срок.",
            "Выбирает свободное устройство и оформляет заявку. Пример: E13, ноутбук.",
        ],
    },
    {
        "title": "2.  Выдача",
        "role": "Пользователь: кладовщик",
        "tone": "blue",
        "lines": [
            "Осматривает устройство.",
            "Подтверждает выдачу сотруднику.",
            "Система фиксирует ответственного, дату выдачи и срок: не больше 10 рабочих дней от первоначальной выдачи.",
        ],
    },
    {
        "title": "3.  Возврат и продление",
        "role": "Пользователь: кладовщик",
        "tone": "green",
        "lines": [
            "Продление подтверждает до текущего срока, в пределах 10 рабочих дней.",
            "Возврат: фиксирует состояние устройства.",
            "Если состояние «исправно», устройство снова на складе и свободно.",
        ],
    },
]


def draw_card(x, y, h, card, accent, soft):
    shadow_round((x, y, x + CW, y + h), 18, WHITE, accent, 2)
    d.rounded_rectangle((x, y, x + CW, y + 8), radius=8, fill=accent)
    d.rectangle((x, y + 4, x + CW, y + 8), fill=accent)
    d.text((x + 28, y + 28), card["title"], font=card_title, fill=accent)
    d.text((x + 28, y + 66), card["role"], font=role_f, fill=INK)
    yy = y + 108
    max_w = CW - 72
    for line in card["lines"]:
        wrapped = wrap(line, regular_s, max_w - 18)
        d.ellipse((x + 28, yy + 6, x + 38, yy + 16), fill=accent)
        for i, part in enumerate(wrapped):
            d.text((x + 50, yy), part, font=regular_s, fill=INK)
            yy += 24
        yy += 10
    return yy


tones = {
    "blue": (BLUE, BLUE_SOFT),
    "green": (GREEN, GREEN_SOFT),
    "amber": (AMBER, AMBER_SOFT),
}

for x, card in zip(xs, top_cards):
    accent, soft = tones[card["tone"]]
    draw_card(x, TOP, CH, card, accent, soft)
    d.rounded_rectangle((x + 20, TOP + CH - 70, x + CW - 20, TOP + CH - 24), radius=10, fill=tones[card["tone"]][1])

# Result strip inside each top card, kept clear of the side arrows.
results = [
    "Результат: заявка уходит кладовщику.",
    "Результат: устройство выдано, срок записан.",
    "Результат: устройство свободно или срок продлён.",
]
for x, text, card in zip(xs, results, top_cards):
    accent = tones[card["tone"]][0]
    d.text((x + 36, TOP + CH - 54), text, font=label_f, fill=accent)

for i, label in enumerate(("заявка", "возврат")):
    x1 = xs[i] + CW + 18
    x2 = xs[i + 1] - 18
    h_arrow(x1, x2, TOP + CH // 2, label)

# Vertical gap: heading on its own row, arrows in the empty band below it.
band_top = TOP + CH + 28
d.text((MARGIN, band_top), "Понятные отказы", font=card_title, fill=AMBER)
arrow_y1 = band_top + 46
REF_TOP = arrow_y1 + 36
for x in xs:
    v_arrow(x + CW // 2, arrow_y1, REF_TOP - 8)

refusals = [
    {
        "title": "Отказ 1.  Устройство недоступно",
        "lines": [
            "E12 — проектор в карантине.",
            "После возврата повреждён разъём. Приоритет у подписанного акта, а не у общей таблицы, где устройство числилось свободным.",
            "Сотрудник видит: «Заблокировано до завершения осмотра».",
        ],
    },
    {
        "title": "Отказ 2.  Уже выдано",
        "lines": [
            "Заявка на устройство со статусом «выдано» отклоняется.",
            "Сообщение: «У устройства один ответственный. Ожидайте возврата».",
            "Кладовщик выдаёт только из состояния «исправно, на складе».",
        ],
    },
    {
        "title": "Отказ 3.  Срок превышен",
        "lines": [
            "Продление свыше 10 рабочих дней от первоначальной выдачи не подтверждается.",
            "Сообщение: «Лимит срока исчерпан. Верните устройство на склад».",
        ],
    },
]

RH = 300
for x, card in zip(xs, refusals):
    shadow_round((x, REF_TOP, x + CW, REF_TOP + RH), 18, WHITE, AMBER, 2)
    d.rectangle((x, REF_TOP, x + 8, REF_TOP + RH), fill=AMBER)
    d.text((x + 28, REF_TOP + 24), card["title"], font=card_title, fill=AMBER)
    yy = REF_TOP + 72
    max_w = CW - 64
    for line in card["lines"]:
        for part in wrap(line, regular_s, max_w):
            d.text((x + 28, yy), part, font=regular_s, fill=INK)
            yy += 26
        yy += 8

footer = (
    "Что изменилось относительно первоначального прототипа: добавлены роли сотрудника и кладовщика, "
    "поле срока 10 рабочих дней, статус «карантин» и понятные отказы. "
    "Источники: сведения заказчика, правила 1–3, расхождение по E12."
)
yy = REF_TOP + RH + 28
for part in wrap(footer, small, W - 2 * MARGIN):
    d.text((MARGIN, yy), part, font=small, fill=MUTED)
    yy += 22

out = r"C:\Users\phan7\Desktop\project_mai\utochnenny_prototip.png"
img.save(out, "PNG")
print(out)
