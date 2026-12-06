# -*- coding: utf-8 -*-
"""Лист 1. Вариант схемы 2: простой ряд из трёх состояний."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1560, 860
BG = (255, 255, 255)
INK = (40, 40, 40)
MUTED = (90, 90, 90)
LINE = (70, 70, 70)
BOX = (248, 249, 251)
BLUE = (36, 78, 138)

regular = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 18)
regular_s = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 16)
small = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 15)
tiny = ImageFont.truetype(r"C:\Windows\Fonts\segoeui.ttf", 13)
title_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 26)
box_title = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 20)
label_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 16)
value_f = ImageFont.truetype(r"C:\Windows\Fonts\segoeuib.ttf", 18)

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((64, 40), "Первоначальный прототип  ·  студия «Фокус»", font=title_f, fill=INK)
d.text(
    (64, 82),
    "Ноутбук NB-014. Меняются только статус и поле «у кого». Номер и тип остаются.",
    font=regular,
    fill=MUTED,
)
d.line((64, 122, 1496, 122), fill=(210, 210, 210), width=1)

boxes = [
    ("1. До выдачи", "свободен", "—"),
    ("2. После выдачи", "выдан", "Иванов"),
    ("3. После возврата", "свободен", "—"),
]

BW, BH = 360, 210
GAP = 150
ROW_W = BW * 3 + GAP * 2
X0 = (W - ROW_W) // 2
Y0 = 180


def arrow(x1, x2, y):
    d.line((x1, y, x2 - 12, y), fill=LINE, width=2)
    d.polygon([(x2 - 13, y - 6), (x2, y), (x2 - 13, y + 6)], fill=LINE)


def center(x, y, w, text, font, fill):
    tw = d.textlength(text, font=font)
    d.text((x + (w - tw) / 2, y), text, font=font, fill=fill)


for i, (name, status, who) in enumerate(boxes):
    x = X0 + i * (BW + GAP)
    d.rectangle((x, Y0, x + BW, Y0 + BH), fill=BOX, outline=LINE, width=2)
    d.text((x + 24, Y0 + 22), name, font=box_title, fill=BLUE)
    d.line((x + 24, Y0 + 58, x + BW - 24, Y0 + 58), fill=(210, 214, 220), width=1)
    d.text((x + 24, Y0 + 80), "Статус", font=small, fill=MUTED)
    d.text((x + 24, Y0 + 102), status, font=value_f, fill=INK)
    d.text((x + 24, Y0 + 140), "У кого", font=small, fill=MUTED)
    d.text((x + 24, Y0 + 162), who, font=value_f, fill=INK)
    if i < 2:
        x1 = x + BW + 16
        x2 = x + BW + GAP - 16
        mid = (x1 + x2) / 2
        word = "Выдача" if i == 0 else "Возврат"
        tw = d.textlength(word, font=label_f)
        d.text((mid - tw / 2, Y0 + 78), word, font=label_f, fill=INK)
        arrow(x1, x2, Y0 + 112)

notes = [
    "Выдача. Пользователь выбирает свободный ноутбук NB-014 и сотрудника Иванова, затем подтверждает.",
    "Статус становится «выдан», в поле «у кого» записывается Иванов.",
    "",
    "Возврат. Пользователь находит этот ноутбук и принимает его обратно.",
    "Статус снова «свободен», поле «у кого» пустое.",
]
y = 440
for line in notes:
    d.text((X0, y), line, font=regular_s, fill=INK)
    y += 28

d.line((X0, 600, X0 + ROW_W, 600), fill=(210, 210, 210), width=1)
d.text((X0, 624), "Предположение", font=label_f, fill=INK)
d.text(
    (X0, 654),
    "Выдачу и возврат делает один ответственный сотрудник. Срок возврата не задан — это нужно проверить у заказчика.",
    font=regular_s,
    fill=INK,
)
d.text(
    (X0, 684),
    "Имя и инвентарный номер на схеме — примеры, не сведения заказчика.",
    font=regular_s,
    fill=MUTED,
)

d.text(
    (64, 800),
    "Лист 1  ·  вариант 03  ·  «Зеленые арбузы»  ·  вариант схемы 2",
    font=tiny,
    fill=MUTED,
)

out = r"C:\Users\phan7\Desktop\project_mai\prototip_list1_v2.png"
img.save(out, "PNG")
print(out)
