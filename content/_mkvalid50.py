# -*- coding: utf-8 -*-
"""Gera _validate_seq50.py a partir do validador do run anterior, com os nomes novos."""
src = open('content/_validate_seq49.py', encoding='utf-8').read()

rep = [
    ('artigo #49', 'artigo #50'),
    ('2026-12-03', '2026-12-08'),
    ('cultura-mahjong/mahjong-poesia-chinesa/index.html', 'cultura-mahjong/mahjong-caligrafia/index.html'),
    ('en/culture-mahjong/mahjong-chinese-poetry/index.html', 'en/culture-mahjong/mahjong-calligraphy/index.html'),
    ('https://jogomahjong.com/cultura-mahjong/mahjong-poesia-chinesa/',
     'https://jogomahjong.com/cultura-mahjong/mahjong-caligrafia/'),
    ('https://en.jogomahjong.com/culture-mahjong/mahjong-chinese-poetry/',
     'https://en.jogomahjong.com/culture-mahjong/mahjong-calligraphy/'),
    ('"poesia chinesa" in hub_pt', '"caligrafia" in hub_pt'),
    ('"Chinese Poetry" in hub_en', '"Calligraphy" in hub_en'),
    ('n_pt >= 25', 'n_pt >= 26'),
    ('l.startswith("49,")', 'l.startswith("50,")'),
    ('linha 49', 'linha 50'),
    (',Gerado,") == 49', ',Gerado,") == 50'),
    ('"cultura-mahjong/mahjong-zodiaco-chines/index.html",\n           "cultura-mahjong/mahjong-feng-shui/index.html",',
     '"cultura-mahjong/mahjong-poesia-chinesa/index.html",\n           "cultura-mahjong/mahjong-zodiaco-chines/index.html",'),
    ('"en/culture-mahjong/mahjong-chinese-zodiac/index.html",\n           "en/culture-mahjong/mahjong-feng-shui/index.html",',
     '"en/culture-mahjong/mahjong-chinese-poetry/index.html",\n           "en/culture-mahjong/mahjong-chinese-zodiac/index.html",'),
]
for a, b in rep:
    assert a in src, a[:60]
    src = src.replace(a, b)

open('content/_validate_seq50.py', 'w', encoding='utf-8').write(src)
print('OK escrito')
