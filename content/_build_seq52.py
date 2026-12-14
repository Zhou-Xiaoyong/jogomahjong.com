# -*- coding: utf-8 -*-
"""Build do artigo seq=52 — como ganhar no mahjong solitario (HowTo/Estrategia)."""
import os, re, io

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SLUG_PT = "como-ganhar-mahjong-solitario"
SLUG_EN = "how-to-win-mahjong-solitaire"
DIR_PT = "como-jogar-mahjong/" + SLUG_PT
DIR_EN = "how-to-play-mahjong/" + SLUG_EN

CANON_PT = "https://jogomahjong.com/" + DIR_PT + "/"
CANON_EN = "https://en.jogomahjong.com/" + DIR_EN + "/"

TITLE_PT = "Como ganhar no Mahjong Solitário: as 32 peças livres e a conta de cada jogada"
TITLE_EN = "How to Win at Mahjong Solitaire: The 32 Free Tiles and the Math of Every Move"

DESC_PT = ("O tabuleiro abre com 32 peças livres em 112. Veja o que cada remoção devolve, "
           "quais faces têm só duas cópias e por que a dica não escolhe o melhor par.")
DESC_EN = ("A solitaire board holds 112 tiles and opens 32 of them. Here is what each removal "
           "gives back, which faces exist only twice, and what Hint is really telling you.")

LEAD_PT = ("Um par bem escolhido devolve duas peças novas ao tabuleiro, um par malfeito devolve zero. "
           "No Solitário, essa troca decide a rodada antes de qualquer leitura de peças.")
LEAD_EN = ("One pair hands back two fresh tiles. The next one hands back nothing. "
           "That trade, more than the search for a match, is what decides a solitaire round.")

BODY_PT = """<h2>Trinta e duas peças livres na abertura</h2>
<p>O tabuleiro do Solitário tem 112 peças em quatro andares: 72 na base, 28 no intermediário, 8 no terceiro e 4 no topo. Desse total, 40 estão tapadas por uma peça de cima e outras 40 estão presas entre duas vizinhas do mesmo andar. Sobram 32 para clicar.</p>
<p>As 32 são as duas pontas de cada uma das oito fileiras da base, mais oito peças do andar intermediário, quatro do terceiro e as quatro do topo.</p>
<p>Antes do primeiro clique, abra <a href="/jogar-mahjong/">uma partida de Mahjong Solitário</a> só para conferir a conta no olho. São 56 pares a desmontar, e o placar de pares começa em zero de 56: o trabalho todo cabe nesse número.</p>

<h2>O que uma remoção devolve</h2>
<p>Cada par retirado pode liberar até três peças: a que estava logo abaixo, quando a peça removida era o único teto dela, e as duas vizinhas da mesma altura que ficaram com um lado vazio.</p>
<p>Na abertura, nenhuma jogada chega a duas. Vinte e oito das 32 peças livres devolvem exatamente uma. As outras quatro não devolvem nada.</p>
<p>Essas quatro são as do topo. A peça que estava embaixo delas continua presa entre as duas vizinhas do andar de baixo e só solta quando uma dessas vizinhas sair.</p>
<p>A conta de bolso sai daí: gastar um par para devolver duas peças deixa você à frente, gastar para devolver zero é empréstimo.</p>

<h2>A fileira de doze manda no tabuleiro</h2>
<p>Quatro fileiras de doze peças somam 48, e 40 delas ficam no miolo. Numa fileira de doze, dez peças têm vizinha dos dois lados; só as duas pontas nascem livres.</p>
<p>A trava vale apenas dentro do mesmo andar. Uma torre de três andares encostada na ponta da fileira não impede a peça de sair. O que segura é a peça ao lado, na mesma altura.</p>
<p>Por isso o miolo dessas quatro fileiras é a última coisa a se abrir. No modo Torre a proporção é pior: são 120 peças e só 38 livres na abertura, como explica <a href="/como-jogar-mahjong/como-jogar-mahjong-torre/">como jogar Mahjong Torre</a>.</p>

<h2>Vinte e duas faces têm quatro cópias, doze têm duas</h2>
<p>O baralho do Solitário não usa as 34 faces em partes iguais. Cinquenta e seis pares distribuídos em ciclo dão quatro cópias às 22 primeiras faces e duas cópias às 12 últimas: 88 mais 24 fecha nas 112 peças.</p>
<p>Isso muda a leitura da mesa. Uma face de quatro cópias pode ser gasta duas vezes e ainda sobra par. Uma face de duas cópias tem um único par no tabuleiro inteiro, e se uma das duas estiver enterrada a outra não serve para nada até ela subir.</p>
<p>Flores e estações nem entram no baralho: aqui só joga o núcleo, ventos, dragões e os três naipes. Quem vem do jogo de quatro pessoas estranha a caixa sem as oito flores. O par segue sendo a unidade do trabalho, e a leitura dele está em <a href="/como-jogar-mahjong/como-fazer-par-mahjong/">como fazer um par no Mahjong</a>.</p>

<h2>A dica encontra um par, não o melhor par</h2>
<p>O botão Dica varre as peças livres na ordem em que o tabuleiro foi montado, e essa ordem começa na base. Ele devolve o primeiro par que fecha, não o que libera mais peças.</p>
<p>Sirva-se dele como alarme, não como conselho. Enquanto a dica achar um par, a rodada está viva. Quando ela responde que não há par livre, o problema é de desenho, não de atenção.</p>
<p>A escolha entre dois pares disponíveis segue a mesma aritmética: fica com o que devolve duas peças e deixa o que devolve uma para depois.</p>

<h2>Embaralhar troca as faces, não as posições</h2>
<p>O botão Embaralhar redistribui os desenhos entre as peças que restaram. Cada posição continua onde estava, e a forma da estrutura também.</p>
<p>Resultado: ele resolve trava de desenho e não resolve trava de estrutura. Três torres com o topo tapado continuam tapadas depois de embaralhar dez vezes.</p>
<p>O momento de apertar é quando aparece o aviso de que não há pares livres, ou um pouco antes, quando as peças livres caem abaixo de seis.</p>

<h2>Os dois números do placar contam coisas diferentes</h2>
<p>Jogadas sobe a cada segundo clique, inclusive nos que não fecham par. Pares só conta remoção concluída, e o teto é 56.</p>
<p>Jogadas subindo com pares parado é o retrato de clique errado. Pares em 56 de 56 é tabuleiro vazio.</p>
<p>O cronômetro não cobra nada de ninguém. Ele serve para comparar duas partidas no mesmo tabuleiro, e é a única medida honesta de melhora que existe aqui.</p>

<h2>As duas últimas peças</h2>
<p>Com duas peças no tabuleiro, as duas costumam estar livres: cada uma tem pelo menos um lado vazio.</p>
<p>Existe uma exceção e ela é cruel. Se uma peça estiver exatamente em cima da outra, a de cima tapa a de baixo, o par se tranca e nenhum embaralhar resolve. A posição é que está errada.</p>
<p>Some a isso o fim da oferta. Com seis peças livres ou menos, um par mal escolhido zera as jogadas com metade do tabuleiro ainda de pé.</p>

<h2>Quando recomeçar</h2>
<p>Recomeçar custa o relógio e mais nada. A partida nova devolve as 112 peças e zera os dois contadores.</p>
<p>Vale apertar quando restarem perto de vinte peças, quatro delas livres e as torres ainda de pé. A exceção é a face de quatro cópias com as quatro à vista: nesse caso existe saída, e vale procurar antes de desistir.</p>
<p>Quem está começando encontra as camadas e os layouts em <a href="/como-jogar-mahjong/como-jogar-mahjong-solitario/">como jogar Mahjong Solitário</a>, e o resto das regras está no <a href="/como-jogar-mahjong/">índice de artigos de como jogar</a>.</p>"""

BODY_EN = """<h2>Thirty-two free tiles, not 112</h2>
<p>The board holds 112 tiles across four levels: 72 on the bottom, 28 above them, 8 on the third and 4 on top. Forty of those have something sitting on them, and another 40 are wedged between two neighbors on the same level. That leaves 32 you may legally touch.</p>
<p>Those 32 are the two ends of each of the eight bottom rows, plus eight tiles from the middle level, four from the third and the four on top.</p>
<p>Before the first click, <a href="/jogar-mahjong/">open a solitaire round</a> just to check the count by eye. The job is 56 pairs, and the pairs counter starts at zero of 56, which is the whole task in one number.</p>

<h2>What one removal gives back</h2>
<p>A removed pair can free up to three tiles: the one directly underneath, when the tile you took was its only cover, and the two neighbors on the same level that end up with an open side.</p>
<p>On the opening move, no pair reaches two. Twenty-eight of the 32 free tiles hand back exactly one. The remaining four hand back nothing at all.</p>
<p>Those four sit on the top level. Whatever was beneath them stays pinned between its two neighbors one level down, and only comes loose when one of those neighbors goes.</p>
<p>So the pocket arithmetic is this: spend a pair to gain two tiles and you are ahead, spend one to gain none and you are borrowing.</p>

<h2>The twelve-tile row runs the board</h2>
<p>Four rows of twelve hold 48 tiles between them, and 40 of those sit in the middle. In a row of twelve, ten tiles have a neighbor on both sides; only the ends start free.</p>
<p>The blocking stops at the level. A three-storey tower leaning on the end of a row does not hold that tile back. What holds it is the tile beside it, at the same height.</p>
<p>Which is why the interior of those four rows is the last thing you see in a round. Tower mode makes the ratio worse: 120 tiles with only 38 open at the start, as set out in <a href="/how-to-play-mahjong/how-to-play-mahjong-tower/">how to play Mahjong Tower</a>.</p>

<h2>Twenty-two faces come in fours, twelve in twos</h2>
<p>The deck does not split its 34 faces evenly. Fifty-six pairs dealt in cycle give four copies to the first 22 faces and two copies to the last 12: 88 and 24, which lands on 112.</p>
<p>That changes how you read the table. A four-copy face can be spent twice with a pair still in reserve. A two-copy face has a single pair on the entire board, and if one of the two is buried, the other is dead weight until it surfaces.</p>
<p>Flowers and seasons are not in this deck. Solitaire here runs on the core set alone: winds, dragons and the three suits. Anyone arriving from the four-player game expects eight flowers and will not find one. Pairs remain the unit of work, and reading them is covered in <a href="/how-to-play-mahjong/how-to-make-pair-mahjong/">how to make a pair in Mahjong</a>.</p>

<h2>Hint finds a pair, not the best pair</h2>
<p>The Hint button walks the free tiles in the order the board was built, and that order starts at the bottom level. It returns the first pair that fits, not the pair that opens the most.</p>
<p>Treat it as a smoke alarm rather than advice. While Hint can still find something, the round is alive. When it reports no free pair, the trouble is the layout, not your eyes.</p>
<p>Choosing between two available pairs runs the same arithmetic: take the one that returns two tiles and leave the single-tile gain for later.</p>

<h2>Shuffle moves the faces, not the tiles</h2>
<p>Shuffle re-deals the symbols among the tiles still on the board. Every position stays where it was, and so does the shape of the structure.</p>
<p>That makes it a fix for a symbol lock and no help at all against a structural one. Three capped towers are still three capped towers after ten shuffles.</p>
<p>Press it when the board says no free pair exists, or just before, once the free tiles drop under six.</p>

<h2>Two counters, two different jobs</h2>
<p>Moves climbs on every second click, including the ones that fail to match. Pairs counts completed removals only, and it tops out at 56.</p>
<p>Moves rising while pairs sits still is a picture of wrong clicks. Pairs at 56 of 56 is an empty board.</p>
<p>The clock charges nothing. It is there so you can compare two rounds on the same layout, and it is the only honest measure of progress you get here.</p>

<h2>The last two tiles</h2>
<p>With two tiles left, both are usually legal: each one has at least one open side.</p>
<p>There is one ugly exception. If a tile sits directly on top of the other, the upper one covers the lower, the pair locks itself, and shuffling cannot save it. The position was the mistake.</p>
<p>Add the supply problem to that. At six free tiles or fewer, one careless pair can leave you with nothing to click while half the board is still standing.</p>

<h2>When to start over</h2>
<p>Starting over costs the clock and nothing else. A new round deals all 112 tiles again and resets both counters.</p>
<p>Take the offer when you are down to roughly twenty tiles, four of them free, with the towers still capped. The exception is a four-copy face with all four in view: that board has a way out, so look for it before you quit.</p>
<p>New to the mode? The layer-by-layer walkthrough is in <a href="/how-to-play-mahjong/how-to-play-mahjong-solitaire/">how to play Mahjong Solitaire</a>, and the rest of the rules sit in the <a href="/how-to-play-mahjong/">article index for how to play</a>.</p>"""

RELATED_PT = """              <li><a href="https://jogomahjong.com/como-jogar-mahjong/como-jogar-mahjong-solitario/">Como jogar Mahjong Solitário: guia completo do modo de um jogador</a></li>
              <li><a href="https://jogomahjong.com/como-jogar-mahjong/como-fazer-par-mahjong/">Como fazer um par no Mahjong: o olho que fecha as 14 peças</a></li>
              <li><a href="https://jogomahjong.com/como-jogar-mahjong/como-jogar-mahjong-torre/">Como jogar Mahjong Torre: 120 peças e só 38 liberadas no início</a></li>
              <li><a href="https://jogomahjong.com/como-jogar-mahjong/">Guia completo: como jogar Mahjong do zero</a></li>
              <li><a href="https://jogomahjong.com/jogar-mahjong/">Jogar Mahjong Solitário online</a></li>"""

RELATED_EN = """              <li><a href="https://en.jogomahjong.com/how-to-play-mahjong/how-to-play-mahjong-solitaire/">How to Play Mahjong Solitaire: The Complete One-Player Guide</a></li>
              <li><a href="https://en.jogomahjong.com/how-to-play-mahjong/how-to-make-pair-mahjong/">How to Make a Pair in Mahjong: The Eye That Closes a 14-Tile Hand</a></li>
              <li><a href="https://en.jogomahjong.com/how-to-play-mahjong/how-to-play-mahjong-tower/">How to Play Mahjong Tower: 120 Tiles, Only 38 Free at the Start</a></li>
              <li><a href="https://en.jogomahjong.com/how-to-play-mahjong/">How to Play Mahjong: the full guide</a></li>
              <li><a href="https://en.jogomahjong.com/jogar-mahjong/">Play Mahjong Solitaire online</a></li>"""


def fill(tpl, mapping):
    out = tpl
    for k, v in mapping.items():
        out = out.replace("{{%s}}" % k, v)
    return out


def words(html):
    txt = re.sub(r"<[^>]+>", " ", html)
    txt = txt.replace("&nbsp;", " ")
    return len([w for w in re.split(r"\s+", txt) if w.strip()])


pt_tpl = io.open(os.path.join(ROOT, "content", "article-template.html"), encoding="utf-8").read()
en_tpl = io.open(os.path.join(ROOT, "content", "article-template-en.html"), encoding="utf-8").read()

pt = fill(pt_tpl, {
    "TITLE": TITLE_PT, "DESCRIPTION": DESC_PT,
    "JSON_HEADLINE": TITLE_PT, "JSON_DESCRIPTION": DESC_PT,
    "CANONICAL_PT": CANON_PT, "CANONICAL_EN": CANON_EN,
    "EYEBROW": "Como jogar · Estratégia", "H1": TITLE_PT, "LEAD": LEAD_PT,
    "BODY": BODY_PT, "RELATED_LINKS": RELATED_PT,
    "SIDEBOX_PLAY": '            <li><a href="/jogar-mahjong/">Mahjong Solitário</a></li>',
    "SECTION_LABEL_PT": "Como jogar", "HUB_URL_PT": "/como-jogar-mahjong/",
})

en = fill(en_tpl, {
    "TITLE": TITLE_EN, "DESCRIPTION": DESC_EN,
    "JSON_HEADLINE": TITLE_EN, "JSON_DESCRIPTION": DESC_EN,
    "CANONICAL_PT": CANON_PT, "CANONICAL_EN": CANON_EN,
    "EYEBROW": "How to Play · Strategy", "H1": TITLE_EN, "LEAD": LEAD_EN,
    "BODY": BODY_EN, "RELATED_LINKS": RELATED_EN,
    "SIDEBOX_PLAY": '            <li><a href="/jogar-mahjong/">Mahjong Solitaire</a></li>',
    "SECTION_LABEL_EN": "How to Play", "HUB_URL_EN": "/how-to-play-mahjong/",
})

for html, rel in ((pt, DIR_PT), (en, DIR_EN.replace("how-to-play", "en/how-to-play"))):
    dest = os.path.join(ROOT, rel, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    io.open(dest, "w", encoding="utf-8", newline="\n").write(html)
    print("WROTE", dest)

# contagens
def article_words(html):
    a = html.split('<article class="article">')[1].split('<div class="related-internal">')[0]
    return words(a)

print("PT corpo:", words(BODY_PT), "article:", article_words(pt), "doc:", words(pt))
print("EN corpo:", words(BODY_EN), "article:", article_words(en), "doc:", words(en))
print("placeholders restantes PT/EN:", pt.count("{{"), en.count("{{"))
