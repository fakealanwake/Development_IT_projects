# -*- coding: utf-8 -*-
"""Лист 1. Альтернативная схема: состояния одного устройства."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1680, 980
PAPER = (250, 247, 242)
INK = (41, 37, 36)
MUTED = (87, 83, 78)
LINE = (214, 211, 206)
CARD = (255, 253, 250)
GREEN = (22, 101, 52)
GREEN_SOFT = (220, 252, 231)
AMBER = (154, 52, 18)
AMBER_SOFT = (255, 237, 213)
BROWN = (120, 53, 15)

regular = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 16)
regular_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 14)
tiny = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 13)
bold_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 28)
bold_status = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 34)
bold = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 16)
bold_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 14)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def rr(xy, radius, fill, outline=None, width=1):
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)


def center(x, y, w, s, font, fill):
    tw = d.textlength(s, font=font)
    d.text((x + (w - tw) / 2, y), s, font=font, fill=fill)


def arrow(x1, x2, y, color):
    d.line((x1, y, x2 - 14, y), fill=color, width=4)
    d.polygon([(x2 - 16, y - 8), (x2, y), (x2 - 16, y + 8)], fill=color)


d.text((56, 32), "Первоначальный прототип  ·  студия «Фокус»", font=bold_title, fill=INK)
d.text(
    (56, 74),
    "Та же идея другим видом: у ноутбука меняются только статус и сотрудник. Номер и тип остаются.",
    font=regular,
    fill=MUTED,
)

rr((56, 112, 620, 156), 18, CARD, LINE, 1)
d.text((72, 122), "На всём сценарии одно устройство:  NB-014  ·  ноутбук", font=bold_s, fill=INK)
d.text((640, 122), "Имя и номер — примеры, не сведения заказчика.", font=regular_s, fill=MUTED)

cards = [
    {
        "x": 56,
        "step": "Состояние 1",
        "moment": "До выдачи",
        "status": "Свободен",
        "who": "никого",
        "tone": "free",
        "row_status": "Свободен",
        "row_who": "—",
    },
    {
        "x": 610,
        "step": "Состояние 2",
        "moment": "После выдачи",
        "status": "Выдан",
        "who": "Иванов",
        "tone": "issued",
        "row_status": "Выдан",
        "row_who": "Иванов",
    },
    {
        "x": 1164,
        "step": "Состояние 3",
        "moment": "После возврата",
        "status": "Свободен",
        "who": "никого",
        "tone": "free",
        "row_status": "Свободен",
        "row_who": "—",
    },
]

TOP = 184
CW = 460
CH = 390


def draw_card(card):
    x = card["x"]
    tone = card["tone"]
    bar = GREEN if tone == "free" else AMBER
    soft = GREEN_SOFT if tone == "free" else AMBER_SOFT
    rr((x, TOP, x + CW, TOP + CH), 18, CARD, LINE, 2)
    d.rectangle((x, TOP, x + CW, TOP + 8), fill=bar)
    d.text((x + 24, TOP + 24), card["step"], font=bold_s, fill=bar)
    d.text((x + 24, TOP + 46), card["moment"], font=regular_s, fill=MUTED)
    d.text((x + 24, TOP + 88), "Статус", font=tiny, fill=MUTED)
    d.text((x + 24, TOP + 108), card["status"], font=bold_status, fill=bar)
    d.text((x + 24, TOP + 164), "У кого устройство", font=tiny, fill=MUTED)
    d.text((x + 24, TOP + 186), card["who"], font=bold_status, fill=INK)

    rr((x + 24, TOP + 250, x + CW - 24, TOP + CH - 24), 12, soft)
    d.text((x + 40, TOP + 266), "Строка в списке не меняет номер и тип", font=bold_s, fill=INK)
    headers = ("Номер", "Тип", "Статус", "У кого")
    values = ("NB-014", "Ноутбук", card["row_status"], card["row_who"])
    for i, header in enumerate(headers):
        d.text((x + 40 + i * 100, TOP + 300), header, font=tiny, fill=MUTED)
        d.text((x + 40 + i * 100, TOP + 322), values[i], font=bold_s, fill=INK)


for card in cards:
    draw_card(card)

arrow(56 + CW + 8, 610 - 8, TOP + 150, INK)
arrow(610 + CW + 8, 1164 - 8, TOP + 150, INK)

# Action bands sit under the gaps between cards.
actions = [
    (250, "Выдача", GREEN, GREEN_SOFT, [
        "Пользователь выбирает свободный NB-014",
        "и сотрудника Иванова, затем подтверждает.",
        "Статус становится «выдан».",
    ]),
    (804, "Возврат", AMBER, AMBER_SOFT, [
        "Пользователь находит выданный NB-014",
        "и принимает возврат.",
        "Поле «у кого» снова пустое.",
    ]),
]

for x, title, color, soft, lines in actions:
    rr((x, 600, x + 420, 748), 14, soft, LINE, 1)
    d.text((x + 18, 614), title, font=bold, fill=color)
    d.text((x + 18, 636), "Действие пользователя", font=tiny, fill=MUTED)
    yy = 660
    for line in lines:
        d.text((x + 18, yy), line, font=regular_s, fill=INK)
        yy += 22

rr((56, 776, 1624, 900), 16, CARD, LINE, 1)
d.text((76, 794), "Предположение", font=bold, fill=BROWN)
d.text(
    (76, 822),
    "Выдачу и возврат выполняет один ответственный сотрудник. Срок возврата в сценарии не задан.",
    font=regular,
    fill=INK,
)
d.text(
    (76, 848),
    "Это гипотеза: кто работает со списком и нужен ли срок, ещё нужно спросить у заказчика.",
    font=regular,
    fill=INK,
)

d.text(
    (56, 932),
    "Лист 1  ·  вариант 03  ·  «Зеленые арбузы»  ·  вариант схемы, экраны интерфейса не показаны",
    font=tiny,
    fill=MUTED,
)

out = r"C:\Users\phan7\Desktop\project_mai\prototip_list1_alt.png"
img.save(out, "PNG")
print(out)
