# -*- coding: utf-8 -*-
"""Build do artigo #50 — mahjong e a caligrafia / mahjong and calligraphy."""
import re, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TODAY = "2026-12-08"

SLUG_PT = "mahjong-caligrafia"
SLUG_EN = "mahjong-calligraphy"
ART_PT = "cultura-mahjong/" + SLUG_PT
ART_EN = "culture-mahjong/" + SLUG_EN
CANON_PT = "https://jogomahjong.com/" + ART_PT + "/"
CANON_EN = "https://en.jogomahjong.com/" + ART_EN + "/"

TITLE_PT = "Mahjong e a caligrafia: dezesseis faces escritas, nenhum traço de pincel"
DESC_PT = ("Só dezesseis desenhos de uma caixa cheia trazem letra. A peça guardou a forma antiga do caractere, "
           "foi cortada a faca em espelho e nunca reproduziu a pressão do pincel. O que a caligrafia explica "
           "e o ponto em que ela para.")
LEAD_PT = ("O traço na peça tem a mesma espessura do começo ao fim. A caligrafia explica a forma do "
           "caractere e não explica nada do jogo.")

TITLE_EN = "Mahjong and Calligraphy: Sixteen Written Faces, Not One Brushstroke"
DESC_EN = ("Only sixteen designs in a full box carry writing. The tile kept the old character shapes, was cut "
           "in mirror with a knife and never reproduced brush pressure. What calligraphy explains, and where "
           "it stops.")
LEAD_EN = ("The stroke on a tile holds the same width from start to finish. Calligraphy explains the "
           "shape of the character and nothing about the game.")

BODY_PT = """<h2>Dezesseis faces têm letra, o resto não tem nenhuma</h2>
<p>Abra a caixa e separe as peças que trazem escrita. São dezesseis desenhos: os nove números do naipe de caracteres, os quatro ventos e os três dragões. Círculos e bambus não têm uma letra sequer.</p>
<p>Num jogo de 34 desenhos, isso fica abaixo da metade. Com as oito flores de uma caixa de 144, a fatia encolhe mais.</p>
<p>A conta importa porque desmancha a impressão de que o mahjong é um jogo escrito. É um jogo de símbolos, e só parte deles passou por um pincel.</p>

<h2>A caixa nunca adotou a forma encurtada</h2>
<p>Dez mil é escrito na peça do jeito antigo, doze traços. A versão reduzida, adotada na China continental em 1956, resolve o mesmo caractere em três. Nenhuma fábrica trocou o molde.</p>
<p>Conjunto comprado em Chengdu neste ano continua trazendo a forma longa, e o mesmo vale para leste e para prosperar. O motivo é banal: a arte da face foi fechada antes da reforma e ninguém refez ferramenta por causa de ortografia.</p>
<p>Quem lê a escrita encurtada reconhece as dezesseis sem escrever assim. Quem não lê nada vê desenho, e é por isso que a mesma peça funciona numa mesa em São Paulo e em Osaka.</p>

<h2>De um traço a doze</h2>
<p>A contagem vai de um a doze entre as faces com letra, e é a única medida objetiva que sobrou nelas.</p>
<ul>
<li>Um, dois e três pedem um, dois e três traços.</li>
<li>Sete, oito e nove pedem dois cada.</li>
<li>Cinco e seis pedem quatro. Quatro pede cinco.</li>
<li>O dragão do centro pede quatro. O branco, cinco.</li>
<li>Leste pede oito. Sul, nove. Oeste, seis. Norte, cinco.</li>
<li>Dez mil e prosperar empatam em doze, as duas faces mais carregadas da caixa.</li>
</ul>
<p>Um nove de caracteres soma os dois traços do nove aos doze do dez mil: quatorze, o desenho mais denso do baralho. Um um de círculos não soma nada.</p>

<h2>Lido de cima para baixo</h2>
<p>Na peça de caracteres, o número fica em cima e a palavra dez mil embaixo. Não é enfeite de diagramação: a escrita chinesa desce em coluna, e a peça repete a direção do rolo pendurado na parede.</p>
<p>Ventos e dragões não têm segundo caractere, então um sinal só toma a face inteira, centralizado. É a diferença entre uma placa de duas linhas e um selo de uma palavra.</p>

<h2>A peça não registra pressão de pincel</h2>
<p>Caligrafia é registro de pressão. O pincel desce fino, engorda no meio do traço e sai em ponta, e duas passadas nunca saem iguais.</p>
<p>A face da peça não tem nada disso. A espessura fica constante de ponta a ponta, e as quatro cópias de um desenho são indistinguíveis porque saem do mesmo molde.</p>
<p>O modelo é tipográfico, não caligráfico: uma serifa de imprensa, perto do que o japonês chama de mincho e o chinês de song. Feita para ser lida atravessando a mesa, não a sala.</p>
<p>Antes do plástico, o rosto era osso ou marfim com verso de bambu, e o sinal era aberto com faca. O gravador trabalhava em espelho, desenhando tudo invertido para que a impressão saísse na direção certa. Isso é ofício de entalhador. Calígrafo não usa faca.</p>

<h2>Três pigmentos, nenhuma gradação</h2>
<p>A paleta de uma peça é curta. O vermelho pega o dragão do centro, o verde pega o de prosperar, o preto cobre o resto.</p>
<p>Selo de caligrafia usa outra matéria. A pasta é cinábrio, mineral, e o vermelho do carimbo seca opaco, sem brilho.</p>
<p>Uma folha escrita admite escala: o mesmo bastão de tinta, diluído em água, vai do cinza ao preto cheio. A peça não tem essa faixa. Tem três cores e nenhum meio-tom, porque o pigmento entra em cavidade aberta na superfície e o excesso é retirado antes de secar.</p>

<h2>O branco também foi decidido</h2>
<p>O dragão branco é a única face sem tinta. Em muitos conjuntos é uma moldura vazia, às vezes azul; em outros é a peça lisa, sem nada gravado.</p>
<p>A pintura chinesa trata o vazio como decisão, não como sobra: há tela em que o espaço não pintado carrega o assunto inteiro.</p>
<p>Aqui o vazio cria um problema prático. Peça sem marca alguma se confunde com peça virada para baixo, e é por isso que conjunto com dragão branco liso precisa de dorso estampado.</p>

<h2>A palavra da peça é a palavra da placa</h2>
<p>Em chinês, a peça de jogo usa o mesmo termo que nomeia o tablet memorial do altar da família e a placa pregada na porta de casa.</p>
<p>O jogo, por extenso, é peça de pardal, ou peça de mahjong. A palavra não nasceu na mesa. Saiu da oficina que cortava placa.</p>
<p>Daí o formato: face plana sobre corpo grosso, feito para ficar em pé. Caligrafia pendura na parede. A peça se apoia na própria espessura.</p>

<h2>O que fazer com isso na mesa</h2>
<p>Se o traço é o que puxou você, o exercício útil é escrever os nove números à mão, uma vez, na ordem. Quem já sabe os nove de cor lê as faces de longe e para de virar a peça para conferir.</p>
<p>Sem mesa de quatro, o <a href="/jogar-mahjong/">Solitário</a> espalha 112 peças já viradas e deixa as dezesseis faces com letra à vista, sem relógio correndo.</p>
<p>A exceção é mesa de clube. No meio da mão ninguém quer saber quantos traços tem o dez mil. Guarde o assunto para o intervalo, com as peças já na muralha.</p>
<p>Se o caminho for a arte e não a letra, o <a href="/cultura-mahjong/mahjong-poesia-chinesa/">mahjong e a poesia chinesa</a> mostra a outra ponta do mesmo pincel, e o <a href="/cultura-mahjong/significado-das-pecas-de-mahjong/">significado das peças</a> faz o mapa face por face. O resto está no <a href="/cultura-mahjong/">índice de Cultura</a>.</p>"""

BODY_EN = """<h2>Sixteen faces carry writing. The rest carry none.</h2>
<p>Sort a full box by faces with a character on them and sixteen designs come out: the nine numbers of the character suit, the four winds, the three dragons. Circles and bamboo have no writing at all.</p>
<p>Against the 34 designs in play, that lands under half. Count the eight flowers in a 144-tile box and the share falls again.</p>
<p>The number is worth having because it undoes the feeling that this is a written game. It is a game of symbols, and only some of them went past a brush.</p>

<h2>The box never took the short forms</h2>
<p>Ten thousand is printed on the tile in its old shape, twelve strokes of it. The shortened version adopted in mainland China in 1956 does the same character in three. No factory changed the mold.</p>
<p>A set bought in Chengdu this year still prints the long form, and east and prosper follow the same line. The reason is dull. The artwork was locked before the reform, and nobody recut a tool over spelling.</p>
<p>Readers of the shortened script recognize all sixteen without writing them that way. Someone who reads no Chinese sees pattern, which is how one tile works at a table in São Paulo and in Osaka.</p>

<h2>One stroke up to twelve</h2>
<p>Counts run from one to twelve across the written faces, and the count is the only objective measure left on them.</p>
<ul>
<li>One, two and three ask for one, two and three strokes.</li>
<li>Seven, eight and nine ask for two each.</li>
<li>Five and six ask for four. Four asks for five.</li>
<li>The center dragon asks for four. The white one, five.</li>
<li>East asks for eight. South nine, west six, north five.</li>
<li>Ten thousand and prosper tie at twelve, the two heaviest faces in the box.</li>
</ul>
<p>A nine of characters adds the two strokes of nine to the twelve of ten thousand: fourteen, the densest design in the deck. A one of circles adds nothing.</p>

<h2>Read from the top down</h2>
<p>On a character tile the number sits above and the words for ten thousand below. Nothing decorative about it. Chinese runs down a column, and the tile follows the direction of a scroll on a wall.</p>
<p>Winds and dragons carry no second character, so a single mark fills the face, centered. That is the gap between a plaque with two lines and a seal with one word.</p>

<h2>No brush pressure anywhere on the face</h2>
<p>Calligraphy records pressure. The brush lands thin, widens through the middle of a stroke and lifts to a point. Two passes never match.</p>
<p>A tile face has none of it. Weight stays flat end to end, and the four copies of one design are indistinguishable because they come off one mold.</p>
<p>The model is typographic rather than calligraphic: a print serif, close to what Japanese calls mincho and Chinese calls song. Built to be read across a table, not across a room.</p>
<p>Before plastic, the face was bone or ivory on a bamboo back and the mark was opened with a knife. The carver worked in mirror, drawing everything backwards so the print landed the right way round. That is a carver's trade. A calligrapher does not hold a knife.</p>

<h2>Three pigments, no shading</h2>
<p>The palette is short. Red takes the center dragon, green takes prosper, black covers everything else.</p>
<p>A calligraphy seal runs on different material. The paste is cinnabar, a mineral, and the red of a stamp dries flat instead of glossy.</p>
<p>Written paper allows a scale: one ink stick and a little water carry grey all the way to solid black. The tile has no such range. It has three colors and nothing between them, because pigment fills a cavity cut into the surface and the surplus gets wiped off before it dries.</p>

<h2>The blank was a decision too</h2>
<p>The white dragon is the only face with no ink on it. In many sets it is an empty frame, sometimes blue. In others it is a smooth tile with nothing engraved.</p>
<p>Chinese painting treats emptiness as a decision rather than a leftover: whole pictures turn on the part nobody painted.</p>
<p>On a tile the blank causes a practical problem. A face with no marking reads as a tile turned down, which is why a set with a plain white dragon needs a patterned back.</p>

<h2>The word for tile is the word for plaque</h2>
<p>In Chinese, a playing piece shares its name with the memorial tablet kept on a family altar and with the plate nailed to a front door.</p>
<p>Spelled out, the game is sparrow tile, or mahjong tile. The word did not start at a table. It came out of the workshop that cut plaques.</p>
<p>Which explains the shape: flat face on a thick body, built to stand. Calligraphy hangs on a wall. A tile rests on its own edge.</p>

<h2>What to do with this at the table</h2>
<p>If the strokes are what pulled you in, write the nine numbers out by hand once, in order. Anyone who has all nine by heart reads the faces from across the table and stops turning tiles over to check.</p>
<p>With no four-player table, <a href="/jogar-mahjong/">Solitaire</a> spreads 112 tiles already turned and keeps all sixteen written faces in view, with no clock running.</p>
<p>The exception is a club table. Mid-hand, nobody wants a stroke count for ten thousand. Keep it for the break, once the tiles are back in the wall.</p>
<p>If the pull is art rather than writing, <a href="/culture-mahjong/mahjong-chinese-poetry/">mahjong and Chinese poetry</a> covers the other end of the same brush, and <a href="/culture-mahjong/meaning-of-mahjong-tiles/">the meaning of the tiles</a> maps every face one by one. The rest sits in the <a href="/culture-mahjong/">Culture index</a>.</p>"""

RELATED_PT = """              <li><a href="https://jogomahjong.com/cultura-mahjong/mahjong-poesia-chinesa/">Mahjong e a poesia chinesa: mil anos de verso antes da primeira peça</a></li>
              <li><a href="https://jogomahjong.com/cultura-mahjong/significado-das-pecas-de-mahjong/">Significado das peças de Mahjong: o que cada símbolo representa</a></li>
              <li><a href="https://jogomahjong.com/jogar-mahjong/">Jogar Mahjong Solitário grátis</a></li>
              <li><a href="https://jogomahjong.com/cultura-mahjong/">Todos os artigos de Cultura</a></li>"""

RELATED_EN = """              <li><a href="https://en.jogomahjong.com/culture-mahjong/mahjong-chinese-poetry/">Mahjong and Chinese Poetry: A Thousand Years of Verse Before the First Tile</a></li>
              <li><a href="https://en.jogomahjong.com/culture-mahjong/meaning-of-mahjong-tiles/">Meaning of Mahjong Tiles: What Each Symbol Represents</a></li>
              <li><a href="https://en.jogomahjong.com/jogar-mahjong/">Play Mahjong Solitaire free</a></li>
              <li><a href="https://en.jogomahjong.com/culture-mahjong/">All Culture articles</a></li>"""


def fill(tpl, mapping):
    out = tpl
    for k, v in mapping.items():
        out = out.replace("{{%s}}" % k, v)
    left = re.findall(r"\{\{[A-Z_]+\}\}", out)
    assert not left, "placeholders restantes: %s" % sorted(set(left))
    return out


def wc(text):
    plain = re.sub(r"<[^>]+>", " ", text)
    plain = re.sub(r"\s+", " ", plain).strip()
    return len(plain.split())


def main():
    tpl_pt = open(os.path.join(ROOT, "content", "article-template.html"), encoding="utf-8").read()
    tpl_en = open(os.path.join(ROOT, "content", "article-template-en.html"), encoding="utf-8").read()

    pt = fill(tpl_pt, {
        "TITLE": TITLE_PT,
        "DESCRIPTION": DESC_PT,
        "CANONICAL_PT": CANON_PT,
        "CANONICAL_EN": CANON_EN,
        "JSON_HEADLINE": TITLE_PT,
        "JSON_DESCRIPTION": DESC_PT,
        "EYEBROW": "Cultura · Artes",
        "H1": TITLE_PT,
        "LEAD": LEAD_PT,
        "BODY": BODY_PT,
        "RELATED_LINKS": RELATED_PT,
        "SIDEBOX_PLAY": '            <li><a href="/jogar-mahjong/">Mahjong Solitário</a></li>',
        "SECTION_LABEL_PT": "Cultura",
        "HUB_URL_PT": "/cultura-mahjong/",
    })

    en = fill(tpl_en, {
        "TITLE": TITLE_EN,
        "DESCRIPTION": DESC_EN,
        "CANONICAL_PT": CANON_PT,
        "CANONICAL_EN": CANON_EN,
        "JSON_HEADLINE": TITLE_EN,
        "JSON_DESCRIPTION": DESC_EN,
        "EYEBROW": "Culture · Arts",
        "H1": TITLE_EN,
        "LEAD": LEAD_EN,
        "BODY": BODY_EN,
        "RELATED_LINKS": RELATED_EN,
        "SIDEBOX_PLAY": '            <li><a href="/jogar-mahjong/">Mahjong Solitaire</a></li>',
        "SECTION_LABEL_EN": "Culture",
        "HUB_URL_EN": "/culture-mahjong/",
    })

    pt_dir = os.path.join(ROOT, *ART_PT.split("/"))
    en_dir = os.path.join(ROOT, "en", *ART_EN.split("/"))
    os.makedirs(pt_dir, exist_ok=True)
    os.makedirs(en_dir, exist_ok=True)
    open(os.path.join(pt_dir, "index.html"), "w", encoding="utf-8").write(pt)
    open(os.path.join(en_dir, "index.html"), "w", encoding="utf-8").write(en)

    def art_wc(h):
        body = h.split('<article class="article">')[1].split("</article>")[0]
        return wc(re.sub(r'(?s)<div class="related-internal">.*', "", body))

    print("PT body words :", wc(BODY_PT))
    print("EN body words :", wc(BODY_EN))
    print("PT article wc :", art_wc(pt))
    print("EN article wc :", art_wc(en))
    print("h2 PT/EN      :", len(re.findall(r"<h2>", BODY_PT)), len(re.findall(r"<h2>", BODY_EN)))
    print("em dash PT/EN :", BODY_PT.count("—"), BODY_EN.count("—"))
    print("CJK PT/EN     :", len(re.findall(r"[\u3400-\u9fff]", pt)), len(re.findall(r"[\u3400-\u9fff]", en)))
    print("OK build")


if __name__ == "__main__":
    main()
