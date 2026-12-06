# -*- coding: utf-8 -*-
"""Лист 1. Первоначальный прототип по идее: статус и держатель."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1680, 980
BG = (244, 246, 249)
INK = (30, 41, 59)
MUTED = (71, 85, 105)
LINE = (203, 213, 225)
CARD = (255, 255, 255)
HEAD = (241, 245, 249)
ACCENT = (30, 64, 175)
GREEN = (21, 128, 61)
AMBER = (146, 64, 14)
BLUE_SOFT = (239, 246, 255)
GREEN_SOFT = (240, 253, 244)
AMBER_SOFT = (255, 251, 235)

regular = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
regular_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 13)
tiny = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 12)
bold = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)
bold_m = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)
bold_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 14)
bold_xs = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 12)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)


def rr(xy, r, fill, outline=None, width=1):
    d.rounded_rectangle(xy, radius=r, fill=fill, outline=outline, width=width)


def text(x, y, s, font, fill):
    d.text((x, y), s, font=font, fill=fill)


def center_text(x, y, w, s, font, fill):
    tw = d.textlength(s, font=font)
    d.text((x + (w - tw) / 2, y), s, font=font, fill=fill)


text(40, 28, "Первоначальный прототип  ·  студия «Фокус»", bold, INK)
text(
    40,
    68,
    "Гипотеза. Новый список устройств: статус «свободен» или «выдан» и сотрудник, у которого устройство находится.",
    regular,
    MUTED,
)

cards = [
    (40, "1", "Список оборудования"),
    (580, "2", "Выдача"),
    (1120, "3", "Возврат"),
]
CW, CH = 520, 640
TOP = 112


def card(x, num, title):
    rr((x, TOP, x + CW, TOP + CH), 16, CARD, LINE, 2)
    d.rounded_rectangle((x, TOP, x + CW, TOP + 52), radius=16, fill=HEAD)
    d.rectangle((x, TOP + 26, x + CW, TOP + 52), fill=HEAD)
    d.ellipse((x + 16, TOP + 14, x + 38, TOP + 36), fill=ACCENT)
    center_text(x + 16, TOP + 16, 22, num, bold_xs, (255, 255, 255))
    text(x + 50, TOP + 14, title, bold_m, INK)


def badge(x, y, label, kind):
    bg, fg = (GREEN_SOFT, GREEN) if kind == "free" else (AMBER_SOFT, AMBER)
    tw = d.textlength(label, font=bold_xs)
    rr((x, y, x + tw + 18, y + 22), 11, bg)
    text(x + 9, y + 3, label, bold_xs, fg)


def field(x, y, w, caption, value):
    text(x, y, caption, tiny, MUTED)
    rr((x, y + 18, x + w, y + 58), 8, (248, 250, 252), LINE, 1)
    text(x + 12, y + 28, value, regular, INK)


def button(x, y, w, label, primary=True):
    fill = ACCENT if primary else CARD
    fg = (255, 255, 255) if primary else INK
    outline = ACCENT if primary else LINE
    rr((x, y, x + w, y + 40), 8, fill, outline, 1)
    center_text(x, y + 10, w, label, bold_s, fg)


def note(x, y, w, h, title, lines, kind):
    styles = {
        "blue": (BLUE_SOFT, (191, 219, 254), ACCENT),
        "green": (GREEN_SOFT, (187, 247, 208), GREEN),
        "amber": (AMBER_SOFT, (253, 230, 138), AMBER),
    }
    bg, border, title_c = styles[kind]
    rr((x, y, x + w, y + h), 10, bg, border, 1)
    text(x + 14, y + 12, title, bold_xs, title_c)
    yy = y + 34
    for line in lines:
        text(x + 14, yy, line, regular_s, INK)
        yy += 20


def caption(x, action, result):
    y = TOP + CH + 18
    text(x, y, "Действие пользователя", bold_xs, ACCENT)
    text(x, y + 20, action, regular_s, INK)
    text(x, y + 48, "Результат", bold_xs, GREEN)
    text(x, y + 68, result, regular_s, INK)


# --- 1. Список ---
x = 40
card(x, "1", "Список оборудования")
text(x + 20, TOP + 64, "Смотрит, у кого сейчас устройство", regular_s, MUTED)

rows = [
    ("NB-014", "Ноутбук", "issued", "Иванов"),
    ("PR-003", "Проектор", "free", "—"),
    ("NB-021", "Ноутбук", "free", "—"),
]
table_top = TOP + 96
d.rectangle((x + 16, table_top, x + CW - 16, table_top + 32), fill=HEAD)
for i, header in enumerate(("Инв. номер", "Тип", "Статус", "У кого")):
    text(x + 28 + i * 120, table_top + 8, header, tiny, MUTED)
for i, (num, kind, status, who) in enumerate(rows):
    yy = table_top + 32 + i * 40
    d.line((x + 16, yy + 40, x + CW - 16, yy + 40), fill=LINE)
    text(x + 28, yy + 12, num, regular_s, INK)
    text(x + 148, yy + 12, kind, regular_s, INK)
    badge(x + 268, yy + 9, "Выдан" if status == "issued" else "Свободен", "out" if status == "issued" else "free")
    text(x + 388, yy + 12, who, regular_s, INK)

button(x + 20, TOP + 268, 220, "Выдать свободное")
button(x + 252, TOP + 268, 200, "Принять возврат", primary=False)
note(
    x + 20,
    TOP + 328,
    CW - 40,
    78,
    "Предположение",
    [
        "Список ведёт один ответственный сотрудник.",
        "В строке только номер, тип, статус и держатель.",
    ],
    "blue",
)
caption(
    x + 20,
    "Открывает список и смотрит колонку «У кого».",
    "NB-014 выдан Иванову. PR-003 свободен, держателя нет.",
)

# --- 2. Выдача ---
x = 580
card(x, "2", "Выдача")
text(x + 20, TOP + 64, "Свободное устройство записывается на сотрудника", regular_s, MUTED)
field(x + 20, TOP + 100, CW - 40, "Устройство", "PR-003  ·  Проектор")
field(x + 20, TOP + 176, CW - 40, "Сейчас", "Статус «свободен», держателя нет")
field(x + 20, TOP + 252, CW - 40, "Кому выдать", "Петрова")
button(x + 20, TOP + 336, 240, "Подтвердить выдачу")
note(
    x + 20,
    TOP + 396,
    CW - 40,
    96,
    "После подтверждения",
    [
        "Статус меняется на «выдан».",
        "В поле «у кого» записывается Петрова.",
        "В списке PR-003 больше не свободен.",
    ],
    "green",
)
caption(
    x + 20,
    "Выбирает свободное устройство и сотрудника, подтверждает.",
    "PR-003 числится выданным Петровой.",
)

# --- 3. Возврат ---
x = 1120
card(x, "3", "Возврат")
text(x + 20, TOP + 64, "Выданное устройство снова становится свободным", regular_s, MUTED)
field(x + 20, TOP + 100, CW - 40, "Устройство", "NB-014  ·  Ноутбук")
field(x + 20, TOP + 176, CW - 40, "Сейчас", "Статус «выдан», у кого — Иванов")
button(x + 20, TOP + 260, 220, "Принять возврат")
note(
    x + 20,
    TOP + 320,
    CW - 40,
    78,
    "После подтверждения",
    [
        "Статус меняется на «свободен».",
        "Поле «у кого» становится пустым.",
    ],
    "green",
)
note(
    x + 20,
    TOP + 414,
    CW - 40,
    78,
    "Предположение",
    [
        "Срок возврата в этом сценарии не задан.",
        "Его нужно проверить вопросом заказчику.",
    ],
    "amber",
)
caption(
    x + 20,
    "Находит выданное устройство и отмечает возврат.",
    "NB-014 снова свободно, и его можно выдать.",
)

text(
    40,
    H - 32,
    "Лист 1  ·  вариант 03  ·  «Зеленые арбузы»  ·  имена и инвентарные номера на схеме — примеры, не сведения заказчика",
    tiny,
    MUTED,
)

out = r"C:\Users\phan7\Desktop\project_mai\prototip_list1.png"
img.save(out, "PNG")
print(out)
