import json, sys, html
work, times_f, out = sys.argv[1:4]
sys.path.insert(0, work)
from lines import L
from vocab import VOCAB

T = {int(k): v for k, v in json.load(open(times_f)).items()}
fmt = lambda t: f"{int(t)//60}:{int(t)%60:02d}"
e = lambda s: html.escape(s, quote=False)

def find(prefix, after=0):
    for i, x in enumerate(L):
        if i >= after and x[0] != "H" and x[1].startswith(prefix):
            return i
    raise KeyError(prefix)

def sec_start(n):
    for i, x in enumerate(L):
        if x[0] == "H" and x[1].startswith(f"{n}."):
            return T[i + 1]
END = 12 * 60 + 27

def rng(a, b):
    return f"{fmt(sec_start(a))}–{fmt(sec_start(b)) if b else fmt(END)}"

def dlg(*prefixes, after=0):
    rows = []
    for p in prefixes:
        i = find(p, after)
        sp, es, ko = L[i][:3]
        who = "Sofía" if sp == "S" else "Mateo"
        rows.append(f'<div class="dl"><div class="dw {sp}">{who}<span>{fmt(T[i])}</span></div>'
                    f'<div><b>{e(es)}</b><small>{e(ko)}</small></div></div>')
    return '<div class="dlg">' + "".join(rows) + "</div>"

def ask(*qs):
    rows = []
    for who, q in qs:
        rows.append(f'<div class="dl"><div class="dw {who[0]}">{who}</div><div><b>{q}</b></div></div>'
                    f'<div class="dl"><div class="dw T">Tú</div><div class="ans"></div></div>')
    return '<div class="dlg">' + "".join(rows) + "</div>"

def lesson(no, rng_, title, sub, goals):
    g = "".join(f"<li>{x}</li>" for x in goals)
    return (f'<section class="lesson"><div class="hd"><div class="k">LESSON {no} · {rng_}</div><h1>{title}</h1>'
            f'<div class="s">{sub}</div></div><div class="goal"><b>오늘의 목표</b><ul>{g}</ul></div>')

def h(tag, title, cls=""):
    return f'<h2 class="{cls}"><span class="tag">{tag}</span>{title}</h2>'

def blanks(items, start=1):
    return '<ol class="q">' + "".join(f"<li><span class=n>{i}</span>{x}</li>" for i, x in enumerate(items, start)) + "</ol>"

B = '<span class="bl"></span>'
BS = '<span class="bl s"></span>'

P = []
P.append(f"""<section class="cover"><div class="stripe"></div>
<div class="ct"><h1>왕초보 스페인어<br>나의 취미</h1>
<div class="cs">Easy Spanish Podcast Ep.20 · A1 입문 · 12주차</div>
<div class="big">¿Qué te gusta hacer en tu tiempo libre?</div>
<table class="toc">
<tr><th>시작</th><td>발음 포인트 · me gusta + 동사원형 · 현재형 yo / tú</td></tr>
<tr><th>LESSON 1</th><td>독서와 음악 · Me gusta leer · ¿Qué tipo de música?</td></tr>
<tr><th>LESSON 2</th><td>요리와 운동 · Cocino pasta · Juego al fútbol · Prefiero correr</td></tr>
<tr><th>LESSON 3</th><td>영화와 이유 말하기 · Mi hobby favorito es… porque…</td></tr>
<tr><th>LESSON 4</th><td>말하기 연습 · 듣기 퀴즈 · 나의 취미 발표</td></tr>
<tr><th>부록</th><td>정답 · 동사표 · 단어장</td></tr>
</table>
<div class="foot">함께 듣기: lkj640.github.io/carrot_spanish → 1월 3일 모임 (문장을 누르면 그 부분부터 재생, 강세 표시 · 한국어 번역 보기 지원)<br>
각 레슨 구성: 오늘의 목표 → 팟캐스트 대화 → 핵심 문법 → 연습 문제 → 말하기 · 12분이라 1–5번 / 6–11번으로 나눠 들어도 좋아요</div></div>
<div class="stripe"></div></section>""")

P.append("""<section class="lesson"><div class="hd"><div class="k">EMPEZAMOS</div><h1>시작하기 전에: 좋아하는 일 말하기</h1></div>
<div class="note g"><b>이 교재로 공부하는 방법</b>① 레슨의 대화를 먼저 읽고 → ② 플레이어에서 해당 문장을 눌러 듣고 → ③ <b>"Repetir la frase"</b>(현재 문장 반복)로 따라 말하고 → ④ 연습 문제를 풀어요. 2주차 <b>좋아하는 음식</b>에서 배운 me gusta를 이번에는 <b>동사</b>와 함께 써요!</div>
""" + h("발음", "이번 에피소드에 나오는 주의할 소리") + """
<table class="t"><tr><th>글자</th><th>소리</th><th>예</th></tr>
<tr><td><b>j</b></td><td>목에서 나는 'ㅎ'</td><td><b>j</b>uego 후에고 · <b>j</b>ugar 후가르</td></tr>
<tr><td><b>c + e, i</b></td><td>스페인: th / 중남미: ㅆ</td><td>a ve<b>ce</b>s 아 베쎄스 · ha<b>ce</b>r 아쎄르</td></tr>
<tr><td><b>h</b></td><td>소리 없음</td><td><b>h</b>ago 아고 · <b>h</b>acer 아쎄르 (단, hobby는 영어처럼 '호비')</td></tr>
<tr><td><b>rr</b></td><td>혀를 여러 번 떨기</td><td>co<b>rr</b>er 꼬레르 · co<b>rr</b>o 꼬로</td></tr>
</table>
""" + h("문법 0-①", "me gusta + 동사원형") + """
<table class="t"><tr><th>뒤에 오는 말</th><th>형태</th><th>예문</th></tr>
<tr><td>동사 (하는 일)</td><td>me <b>gusta</b></td><td>Me <b>gusta</b> leer. 읽는 게 좋아요. · Me <b>gusta</b> leer y cocinar.</td></tr>
<tr><td>하나 (단수)</td><td>me <b>gusta</b></td><td>Me <b>gusta</b> la música. 음악이 좋아요.</td></tr>
<tr><td>여러 개 (복수)</td><td>me <b>gustan</b></td><td>Me <b>gustan</b> las películas. 영화가 좋아요.</td></tr></table>
<p class="sm">동사는 두 개를 말해도 gusta를 그대로 써요. Me gustan leer (✗)</p>
""" + h("문법 0-②", "좋아하는 정도") + """
<table class="t"><tr><td>😍 Me encanta cocinar.</td><td>😊 Me gusta mucho cocinar.</td><td>🙂 Me gusta cocinar.</td></tr>
<tr><td>😐 No mucho. A veces.</td><td>🙁 No me gusta cocinar.</td><td>👉 Prefiero comer. (…가 더 좋아요)</td></tr></table>
<h2><span class="tag">등장인물</span></h2>
<p><b class="cM">Mateo</b> — 음악(팝·록)과 축구를 좋아해요 · 아침에 달리기 · "자는 게 취미"라고 농담해요 · <b class="cS">Sofía</b> — 독서와 요리를 좋아해요 · 일요일에 강아지와 걷기 · 달리기는 싫어해요 · <b class="cT">Tú (나)</b> — 내 취미를 소개할 청취자!</p>
</section>""")

P.append(lesson(1, rng(1, 4), "독서와 음악", "팟캐스트 1. Una tarde libre · 2. Leer · 3. La música",
    ["<b>Me gusta / Me encanta + 동사원형</b>으로 좋아하는 일을 말할 수 있다.", "<b>todos los días · los fines de semana · a veces</b>로 얼마나 자주 하는지 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Imagina que tienes", "Me gusta leer. Leo", "¿Y qué lees?", "Leo novelas", "¿Lees todos los días?", "No, no todos los días. Leo", "Mi hobby favorito es dormir", "Pero no, en serio", "¿Escuchas música todos", "¡Guau!", "Me gusta la música pop", "Me gusta la música latina")
 + h("문법", "얼마나 자주? — 빈도 표현")
 + """<table class="t"><tr><th>표현</th><th>예문</th><th>뜻</th></tr>
<tr><td><b>todos los días</b></td><td>Escucho música <b>todos los días</b>.</td><td>매일 음악을 들어요.</td></tr>
<tr><td><b>los fines de semana</b></td><td>Leo <b>los fines de semana</b>.</td><td>주말마다 읽어요.</td></tr>
<tr><td><b>a veces</b></td><td>Escucho música <b>a veces</b>.</td><td>가끔 음악을 들어요.</td></tr></table>
<div class="note g"><b>질문과 대답에서 동사가 바뀌어요</b> ¿Qué <b>lees</b>? — <b>Leo</b> novelas. · ¿<b>Escuchas</b> música? — Sí, <b>escucho</b> música. (tú는 -s, yo는 -o)</div>"""
 + h("연습 A", "gusta 또는 gustan을 쓰세요.")
 + blanks([f"Me {BS} leer.", f"Me {BS} las historias.", f"Me {BS} la música latina.", f"Me {BS} leer y escuchar música."])
 + h("연습 B", "동사를 yo 형태로 바꾸세요.")
 + blanks([f"(leer) {BS} novelas.", f"(escuchar) {BS} música todos los días."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Te gusta leer? ¿Qué lees?"), ("Mateo", "¿Qué tipo de música te gusta?"))
 + "</section>")

P.append(lesson(2, rng(4, 6), "요리와 운동", "팟캐스트 4. Cocinar · 5. El deporte",
    ["<b>cocino · juego · camino · corro</b>로 내가 하는 일을 말할 수 있다.", "<b>¿Dónde? · ¿Con quién? · ¿Cuándo?</b>로 묻고 답할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("¿Tienes otro hobby, Sofía?", "Sí, me gusta cocinar", "Cocino pasta", "¿Y a ti te gusta cocinar?", "Prefiero comer", "Sí, me encanta hacer deporte", "Sí, juego al fútbol los fines", "Juego en el parque", "Juego con mis amigos", "Camino con mi perro", "Mm, no mucho. Prefiero correr", "¡Qué energía!")
 + h("문법", "jugar al … · hacer deporte · preferir")
 + """<table class="t"><tr><th>표현</th><th>예문</th><th>뜻</th></tr>
<tr><td><b>jugar al</b> + 운동</td><td><b>Juego al</b> fútbol / al tenis.</td><td>축구 / 테니스를 해요.</td></tr>
<tr><td><b>hacer</b> deporte</td><td><b>Hago</b> deporte los domingos.</td><td>일요일마다 운동해요.</td></tr>
<tr><td><b>preferir</b> + 동사원형</td><td><b>Prefiero</b> caminar.</td><td>걷는 게 더 좋아요.</td></tr></table>
<div class="note g"><b>a + el = al</b> jugar a + el fútbol → jugar <b>al</b> fútbol &nbsp;·&nbsp; <b>강조할 때</b> <b>A mí</b> no me gusta correr. 저는 달리기를 안 좋아해요.</div>"""
 + h("연습 A", "질문에 맞는 대답을 이으세요.")
 + blanks([f"¿Dónde juegas? {BS}", f"¿Con quién juegas? {BS}", f"¿Cuándo corres? {BS}", f"¿Qué cocinas? {BS}"])
 + '<p class="sm">ⓐ Con mis amigos. &nbsp; ⓑ Pasta y ensaladas. &nbsp; ⓒ En el parque. &nbsp; ⓓ Por la mañana.</p>'
 + h("연습 B", "동사를 yo 형태로 바꾸세요.")
 + blanks([f"(jugar) {BS} al fútbol.", f"(hacer) {BS} deporte.", f"(preferir) {BS} caminar."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Haces deporte? ¿Qué deporte haces?"), ("Mateo", "¿Qué te gusta más, caminar o correr?"))
 + "</section>")

P.append(lesson(3, rng(6, 8), "영화와 이유 말하기", "팟캐스트 6. Películas y series · 7. Mi hobby favorito es… porque…",
    ["<b>Me gusta ver películas de …</b>로 좋아하는 영화를 말할 수 있다.", "<b>Mi hobby favorito es … porque …</b>로 이유까지 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Sí, claro. Me gusta ver películas", "A mí también me encanta", "Me gustan las películas de comedia", "Veo series de acción", "A veces. Prefiero", "Sofía, ¿cuál es tu hobby", "Mi hobby favorito es leer", "Me gusta leer porque", "No, no es dormir", "Me gusta jugar al fútbol porque")
 + h("문법", "porque — 이유를 붙이기")
 + """<table class="t"><tr><th>취미</th><th>이유</th><th>뜻</th></tr>
<tr><td>Me gusta leer</td><td><b>porque</b> es tranquilo.</td><td>차분해서 좋아요.</td></tr>
<tr><td>Me gusta jugar al fútbol</td><td><b>porque</b> estoy con mis amigos.</td><td>친구들과 함께라서 좋아요.</td></tr>
<tr><td>Me gusta ver películas</td><td><b>porque</b> es divertido.</td><td>재미있어서 좋아요.</td></tr></table>
<div class="note g"><b>영화·드라마 종류</b> de comedia 코미디 · de acción 액션 · de amor 로맨스 · de terror 공포 · de ciencia ficción SF
<br><b>둘 다 좋아할 때</b> Tenemos un hobby en común. 공통 취미가 있네요. · A los dos nos gusta ver películas. 우리 둘 다 영화 보는 걸 좋아해요.</div>"""
 + h("연습 A", "누구 이야기일까요? Sofía, Mateo 또는 los dos(둘 다)를 쓰세요.")
 + blanks([f"Le gusta jugar al fútbol. → {BS}", f"Le gusta leer. → {BS}", f"Ve series de acción. → {BS}", f"Les gusta ver películas. → {BS}"])
 + h("연습 B", "이유를 넣어 문장을 완성하세요.")
 + blanks([f"Me gusta cocinar porque {B}", f"Me gusta escuchar música porque {B}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Qué te gusta ver, películas o series?"), ("Mateo", "¿Cuál es tu hobby favorito? ¿Por qué?"))
 + "</section>")

iQ = find("¿Cuál es el hobby favorito de Sofía?")
iR = find("Ahora, tu desafío final")
P.append(lesson(4, rng(8, None), "말하기 연습과 나의 취미 발표", "팟캐스트 8. Te toca a ti · 9. Una pequeña conversación · 10. Tres preguntas · 11. Repaso y desafío final",
    ["팟캐스트가 주는 문장 틀을 내 이야기로 바꿀 수 있다.", "쉬운 문장 4~5개로 <b>나의 취미</b>를 이어서 말할 수 있다."])
 + h("따라 말하기", "팟캐스트가 주는 문장 틀")
 + """<table class="t"><tr><td><b>En mi tiempo libre,</b> leo.</td><td><b>Me gusta</b> cocinar.</td></tr>
<tr><td><b>No me gusta</b> correr.</td><td><b>Mi hobby favorito es</b> escuchar música.</td></tr></table>"""
 + h("퀴즈", f"듣고 답하기 ({fmt(T[iQ])})")
 + blanks([f"¿Cuál es el hobby favorito de Sofía? {B}", f"¿Qué hace Mateo los fines de semana? {B}", f"¿Qué hobby les gusta a los dos? {B}"])
 + h("최종 미션", f"Mis aficiones — 나의 취미 ({fmt(T[iR])})")
 + """<table class="t mine"><tr><th>질문</th><th>패턴</th><th>나의 문장</th></tr>
<tr><td>제일 좋아하는 취미</td><td><b>Mi hobby favorito es …</b></td><td></td></tr>
<tr><td>이유</td><td><b>Me gusta porque …</b></td><td></td></tr>
<tr><td>언제 · 누구와</td><td><b>Lo hago los fines de semana con …</b></td><td></td></tr>
<tr><td>다른 취미</td><td><b>También me gusta …</b></td><td></td></tr>
<tr><td>안 좋아하는 일</td><td><b>No me gusta … Prefiero …</b></td><td></td></tr></table>
<div class="note y"><b>예시</b> Mi hobby favorito es caminar. Me gusta porque es tranquilo. Camino los domingos con mi amiga. También me gusta ver películas de comedia. No me gusta correr. Prefiero caminar.</div>
""" + h("자기 점검", "이제 할 수 있나요?")
 + '<ul class="chk"><li>me gusta + 동사원형으로 좋아하는 일을 3개 말할 수 있다.</li><li>todos los días · los fines de semana · a veces를 쓸 수 있다.</li><li>juego · hago · prefiero를 말할 수 있다.</li><li>porque로 이유를 붙일 수 있다.</li></ul>'
 + "</section>")

P.append("""<section class="lesson"><div class="hd"><div class="k">APÉNDICE A</div><h1>정답</h1></div>
<div class="ans-list">
<p><b>Lesson 1</b> A: 1 gusta · 2 gustan · 3 gusta · 4 gusta &nbsp;|&nbsp; B: 1 Leo · 2 Escucho</p>
<p><b>Lesson 2</b> A: 1 ⓒ · 2 ⓐ · 3 ⓓ · 4 ⓑ &nbsp;|&nbsp; B: 1 Juego · 2 Hago · 3 Prefiero</p>
<p><b>Lesson 3</b> A: 1 Mateo · 2 Sofía · 3 Mateo · 4 los dos &nbsp;|&nbsp; B: (예) 1 es divertido · 2 es tranquilo</p>
<p><b>Lesson 4</b> 퀴즈: 1 Leer. · 2 Juega al fútbol. · 3 Ver películas.</p>
</div>
<div class="hd" style="margin-top:28px"><div class="k">APÉNDICE B</div><h1>동사표 한눈에 보기</h1></div>
<table class="t"><tr><th>동사</th><th>yo</th><th>tú</th><th>él / ella</th><th>nosotros</th></tr>
<tr><td>leer 읽다</td><td>leo</td><td>lees</td><td>lee</td><td>leemos</td></tr>
<tr><td>escuchar 듣다</td><td>escucho</td><td>escuchas</td><td>escucha</td><td>escuchamos</td></tr>
<tr><td>cocinar 요리하다</td><td>cocino</td><td>cocinas</td><td>cocina</td><td>cocinamos</td></tr>
<tr><td>correr 달리다</td><td>corro</td><td>corres</td><td>corre</td><td>corremos</td></tr>
<tr><td>jugar 놀다, (경기)하다</td><td><b>juego</b></td><td><b>juegas</b></td><td><b>juega</b></td><td>jugamos</td></tr>
<tr><td>preferir 더 좋아하다</td><td><b>prefiero</b></td><td><b>prefieres</b></td><td><b>prefiere</b></td><td>preferimos</td></tr>
<tr><td>ver 보다</td><td><b>veo</b></td><td>ves</td><td>ve</td><td>vemos</td></tr>
<tr><td>hacer 하다</td><td><b>hago</b></td><td>haces</td><td>hace</td><td>hacemos</td></tr></table>
<p class="sm">굵은 글씨는 모양이 바뀌는 형태예요. nosotros에서는 모음이 바뀌지 않아요.</p>
</section>""")

voc = ['<section class="lesson vk"><div class="hd"><div class="k">APÉNDICE C</div><h1>단어장</h1><div class="s">플레이어의 \'단어장\' 탭과 같은 내용이에요. 외운 단어는 □에 체크하세요.</div></div><div class="vcols">']
for title, rows in VOCAB:
    voc.append(f'<table class="t v"><tr><th colspan="2">{e(title)}</th></tr>' + "".join(
        f'<tr><td><span class="cb"></span><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in rows) + "</table>")
voc.append("</div></section>")
P.append("".join(voc))

CSS = open(f"{work}/../book.css", encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스페인어 취미 교재 Ep20</title><style>{CSS}.vk .t.v{{font-size:8.2pt;margin-bottom:7px}}.vk .t.v td,.vk .t.v th{{padding:2px 6px}}</style></head><body>{"".join(P)}</body></html>')
print("ok")
