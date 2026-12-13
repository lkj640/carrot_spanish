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
END = 8 * 60 + 13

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
# ---------- cover ----------
P.append(f"""<section class="cover"><div class="stripe"></div>
<div class="ct"><h1>왕초보 스페인어<br>우리 집 소개하기</h1>
<div class="cs">Easy Spanish Podcast Ep.22 · A1 입문 · 10주차</div>
<div class="big">¿Vives en una casa o en un piso?</div>
<table class="toc">
<tr><th>시작</th><th style="display:none"></th><td>발음 포인트 · '있다'를 말하는 세 가지 방법 (tiene · hay · está)</td></tr>
<tr><th>LESSON 1</th><td>집의 종류와 크기 · Vivo en una casa · Mi piso es pequeño · Tiene dos habitaciones</td></tr>
<tr><th>LESSON 2</th><td>발코니 · 정원 · 좋아하는 공간 · Hay un jardín · Mi habitación favorita es…</td></tr>
<tr><th>LESSON 3</th><td>내 방과 함께 사는 사람 · En mi habitación hay… · Vivo con mi familia</td></tr>
<tr><th>LESSON 4</th><td>따라 말하기 · 듣기 퀴즈 · 우리 집 다섯 문장 발표</td></tr>
<tr><th>부록</th><td>정답 · 집 안 한눈에 보기 · 단어장</td></tr>
</table>
<div class="foot">함께 듣기: lkj640.github.io/carrot_spanish → 12월 20일 모임 (문장을 누르면 그 부분부터 재생, 한국어 번역 보기 지원)<br>
각 레슨 구성: 오늘의 목표 → 팟캐스트 대화 → 핵심 문법 → 단어 → 연습 문제 → 말하기 · 8분짜리라 한 번에 끝까지 듣기 좋아요</div></div>
<div class="stripe"></div></section>""".replace('<th style="display:none"></th>', ''))

# ---------- intro ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">EMPEZAMOS</div><h1>시작하기 전에: '있다'를 말하는 세 가지 방법</h1></div>
<div class="note g"><b>이 교재로 공부하는 방법</b>① 레슨의 대화를 먼저 읽고 → ② 플레이어에서 해당 문장을 눌러 듣고 → ③ <b>"현재 문장 반복"</b> 기능으로 따라 말하고 → ④ 연습 문제를 풀어요. 이번 편은 8분으로 짧고 문장도 쉬워서, 들으면서 바로 내 집 이야기로 바꿔 말해 보기 좋아요!</div>
""" + h("발음", "이번 에피소드에 나오는 주의할 소리") + """
<table class="t"><tr><th>글자</th><th>소리</th><th>예</th></tr>
<tr><td><b>h</b></td><td>소리 없음</td><td><b>h</b>abitación 아비따씨온 · <b>h</b>ay 아이</td></tr>
<tr><td><b>j</b></td><td>목에서 나는 'ㅎ'</td><td><b>j</b>ardín 하르딘</td></tr>
<tr><td><b>ñ</b></td><td>'니' + 모음</td><td>ba<b>ñ</b>o 바뇨 · peque<b>ñ</b>o 뻬께뇨</td></tr>
<tr><td><b>c + e, i</b></td><td>스페인: th / 중남미: ㅆ</td><td>co<b>ci</b>na 꼬씨나 · habita<b>ci</b>ón</td></tr>
<tr><td><b>강세</b></td><td>표시된 곳을 세게</td><td>sal<b>ó</b>n · balc<b>ó</b>n · jard<b>í</b>n · sof<b>á</b> · c<b>ó</b>modo</td></tr>
</table>
""" + h("문법 0", "'있다' 말하기 — tiene · hay · está") + """
<table class="t"><tr><th>형태</th><th>예</th><th>뜻</th></tr>
<tr><td>집 + <b>tiene</b> + 물건</td><td>Mi casa <b>tiene</b> tres habitaciones. · Mi piso <b>tiene</b> un balcón.</td><td>우리 집은 방 세 개를 가지고 있어요.</td></tr>
<tr><td><b>hay</b> + un/una + 물건</td><td><b>Hay</b> un jardín. · En mi habitación <b>hay</b> una cama.</td><td>정원이 있어요. · 제 방에 침대가 있어요.</td></tr>
<tr><td>el/la + 물건 + <b>está</b> + 위치</td><td>Detrás de la puerta <b>está</b> el salón.</td><td>문 뒤에 (그) 거실이 있어요.</td></tr></table>
<div class="two"><div class="box y"><b>hay는 모양이 안 바뀌어요</b>
<p><b>Hay</b> una silla. 의자가 하나 있어요.<br><b>Hay</b> dos baños. 화장실이 두 개 있어요.<br>¿Qué <b>hay</b> en tu habitación? 네 방에 뭐가 있어?</p></div>
<div class="box y"><b>없다는 no를 앞에</b>
<p>Mi casa <b>no tiene</b> balcón. 발코니가 없어요.<br><b>No hay</b> jardín. 정원이 없어요.<br>'없다'일 때는 un/una를 흔히 빼요.</p></div></div>
<h2><span class="tag">등장인물</span></h2>
<p><b class="cS">Sofía</b> — 큰 주택에 가족과 살아요. 방 3개, 화장실 2개, 정원이 있어요. 좋아하는 공간은 거실! · <b class="cM">Mateo</b> — 작은 아파트에 혼자 살아요. 방 2개, 발코니에는 의자와 화분. 좋아하는 공간은 부엌, 가끔 소파에서 자요. · <b class="cT">Tú (나)</b> — 우리 집을 다섯 문장으로 소개할 청취자!</p>
</section>""")

# ---------- Lesson 1 ----------
P.append(lesson(1, rng(1, 4), "집의 종류와 크기", "팟캐스트 1. 오프닝 · 2. 집이에요, 아파트예요? · 3. 방이 몇 개예요?",
    ["<b>Vivo en una casa / en un piso.</b>로 어디에 사는지 말할 수 있다.", "<b>Mi casa es grande / pequeña</b>와 <b>Mi casa tiene … habitaciones</b>로 집의 크기와 방 수를 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("¿Vives en una casa", "Yo vivo en una casa", "Mi casa es grande", "Mi casa no es grande", "¿Tu piso es pequeño?", "Sí, mi piso es pequeño", "¿Cuántas habitaciones tiene", "Mi piso tiene dos", "Mi casa tiene tres", "¿Dos baños?")
 + h("문법", "형용사는 명사의 성(性)에 맞춰요")
 + """<table class="t"><tr><th></th><th>남성 명사 (el / un)</th><th>여성 명사 (la / una)</th></tr>
<tr><td>작은</td><td>Mi <b>piso</b> es pequeñ<b>o</b>.</td><td>Mi <b>casa</b> es pequeñ<b>a</b>.</td></tr>
<tr><td>편안한</td><td>El <b>sofá</b> es cómod<b>o</b>.</td><td>Mi <b>habitación</b> es cómod<b>a</b>.</td></tr>
<tr><td>큰 (안 바뀜)</td><td>Mi piso es <b>grande</b>.</td><td>Mi casa es <b>grande</b>.</td></tr></table>
<div class="note g"><b>un / una + 공간, 둘 이상이면 -s / -es</b> <b>un</b> salón · <b>una</b> cocina · <b>un</b> baño → <b>dos</b> baño<b>s</b> · <b>una</b> habitación → <b>tres</b> habitacion<b>es</b> (복수에서는 강세 표시가 없어져요).
<br><b>piso</b>는 스페인에서 쓰는 말이에요. 중남미에서는 <b>apartamento</b>(멕시코·아르헨티나는 <b>departamento</b>)라고 해요.</div>"""
 + h("연습 A", "알맞은 형태를 쓰세요. (pequeño / pequeña · un / una)")
 + blanks([f"Mi casa es {BS}. (작은)", f"Mi piso es {BS}. (작은)", f"Mi casa tiene {BS} salón y {BS} cocina.", f"Mi piso tiene dos {B} y un {B}. (방 · 화장실)"])
 + h("연습 B", "누구의 집일까요? Sofía 또는 Mateo를 쓰세요.")
 + blanks([f"Tiene tres habitaciones y dos baños. → {BS}", f"Es un piso pequeño. → {BS}", f"Solo tiene un baño. → {BS}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Dónde vives? ¿Casa o piso? ¿Es grande o pequeña?"), ("Sofía", "¿Cuántas habitaciones tiene tu casa?"))
 + "</section>")

# ---------- Lesson 2 ----------
P.append(lesson(2, rng(4, 6), "발코니 · 정원 · 좋아하는 공간", "팟캐스트 4. 발코니와 정원 · 5. 가장 좋아하는 공간",
    ["<b>¿Tu casa tiene …? — Sí, tiene … / No, no tiene …, pero hay …</b>로 묻고 답할 수 있다.", "<b>Mi habitación favorita es … porque me gusta …</b>로 좋아하는 공간과 이유를 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("¿Tu casa tiene balcón?", "No. Mi casa no tiene", "¿Un jardín?", "¿Es grande tu balcón?", "No. No es grande", "Mi habitación favorita es la cocina", "¿La cocina?", "Me gusta cocinar", "¡Claro! Mi habitación", "En el salón hay", "Ah, entiendo. Mi sofá", "Mateo, no duermas")
 + h("문법", "이유 말하기 — ¿Por qué? · Me gusta + 동사원형")
 + """<table class="t"><tr><th>좋아하는 공간</th><th>이유 (Me gusta + 동사원형)</th><th>뜻</th></tr>
<tr><td>la cocina 부엌</td><td>Me gusta <b>cocinar</b> y <b>comer</b>.</td><td>요리하고 먹는 걸 좋아해요.</td></tr>
<tr><td>el salón 거실</td><td>Me gusta <b>ver</b> películas allí.</td><td>거기서 영화 보는 걸 좋아해요.</td></tr>
<tr><td>mi habitación 내 방</td><td>Me gusta <b>leer</b> y <b>dormir</b>.</td><td>책 읽고 자는 걸 좋아해요.</td></tr>
<tr><td>el balcón 발코니</td><td>Me gusta <b>tomar</b> café allí.</td><td>거기서 커피 마시는 걸 좋아해요.</td></tr></table>
<div class="note g"><b>habitación의 두 가지 뜻</b> ① 집의 '방·공간' 전체: Mi <b>habitación favorita</b> es la cocina. ② 잠자는 '내 방(침실)': En <b>mi habitación</b> hay una cama.
<br><b>¡Qué + 명사/형용사!</b> 감탄할 때: ¡Qué <b>lujo</b>! 호화롭네요! · ¡Qué <b>bonito</b>! 예쁘네요! · ¡Qué <b>bien</b>! 좋네요!</div>"""
 + h("연습 A", "tiene 또는 hay를 쓰세요.")
 + blanks([f"Mi piso {BS} un balcón.", f"En el balcón {BS} una silla y una planta.", f"Mi casa no {BS} balcón, pero {BS} un jardín.", f"En el salón {BS} un sofá grande."])
 + h("연습 B", "대화 내용과 맞으면 ○, 틀리면 ✕를 쓰세요.")
 + blanks([f"La casa de Sofía tiene balcón. → {BS}", f"El balcón de Mateo es grande. → {BS}", f"A Mateo le gusta cocinar. → {BS}", f"Sofía ve películas en el salón. → {BS}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Mateo", "¿Tienes balcón o jardín? ¿Qué hay allí?"), ("Mateo", "¿Cuál es tu habitación favorita? ¿Por qué?"))
 + "</section>")

# ---------- Lesson 3 ----------
P.append(lesson(3, rng(6, 8), "내 방과 함께 사는 사람", "팟캐스트 6. 내 방에는 뭐가 있어요? · 7. 누구와 살아요?",
    ["<b>En mi habitación hay … y … También hay …</b>로 내 방에 있는 것을 말할 수 있다.", "<b>Vivo con … / Vivo solo(a).</b>로 누구와 사는지 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Mi habitación es cómoda", "¿Qué hay en tu habitación?", "En mi habitación hay", "Una cama grande, un armario", "¿Tu habitación tiene armario?", "Sí, hay un armario", "Vivo con mi familia", "Yo vivo solo", "Pero ¿te gusta?", "Sí, me gusta.")
 + h("단어", "방에 있는 것 (un / una를 함께 외워요)")
 + """<table class="t"><tr><th>🛏️ una cama</th><th>🚪 un armario</th><th>🪟 una ventana</th><th>🪑 una silla</th><th>🛋️ un sofá</th><th>📺 una televisión</th><th>🪴 una planta</th></tr>
<tr><td>침대</td><td>옷장</td><td>창문</td><td>의자</td><td>소파</td><td>텔레비전</td><td>화분</td></tr></table>
<p class="sm">더 말하고 싶다면: una mesa 탁자 · un escritorio 책상 · una lámpara 스탠드 · un espejo 거울 · una estantería 책장 · un ordenador 컴퓨터</p>"""
 + h("문법", "누구와 살아요? — vivir con")
 + """<table class="t"><tr><td>Vivo <b>con</b> mi familia.</td><td>가족과 살아요.</td><td>Vivo <b>con</b> mi marido / mi mujer.</td><td>남편 / 아내와 살아요.</td></tr>
<tr><td>Vivo <b>con</b> mis padres / mis hijos.</td><td>부모님 / 아이들과 살아요.</td><td>Vivo <b>solo</b>. / Vivo <b>sola</b>.</td><td>혼자 살아요. (남 / 여)</td></tr></table>
<div class="note g"><b>también</b>(…도)은 덧붙일 때: En mi habitación hay una cama. <b>También</b> hay una ventana. · <b>pero</b>(하지만)는 반대될 때: Hay un armario, <b>pero</b> no es muy grande.</div>"""
 + h("연습 A", "내 방을 떠올리며 문장을 완성하세요.")
 + blanks([f"En mi habitación hay {B} y {B}.", f"También hay {B}.", f"Mi habitación es {B}, pero {B}.", f"Vivo {B}."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Qué hay en tu habitación?"), ("Mateo", "¿Vives solo/a o con familia?"))
 + "</section>")

# ---------- Lesson 4 ----------
iP = find("Ahora vamos a practicar")
iQ = find("Muy bien. Ahora un pequeño desafío")
iR = find("Ahora el último desafío")
P.append(lesson(4, rng(8, None), "퀴즈와 우리 집 소개", "팟캐스트 8. 따라 말하기 · 9. 듣기 퀴즈 · 10. 정리와 마지막 도전",
    ["팟캐스트가 멈춘 사이에 내 정보로 문장 5개를 완성해 말할 수 있다.", "쉬운 문장 5개로 <b>우리 집</b>을 이어서 소개할 수 있다."])
 + h("따라 말하기", f"Di estas frases. Completa con tu información. ({fmt(T[iP])})")
 + blanks([f"Vivo en {B}.", f"Mi casa es {B}.", f"Mi casa tiene {B}.", f"Mi habitación favorita es {B}.", f"Vivo con {B}."])
 + h("듣기 퀴즈", f"Tres preguntas sobre nosotros ({fmt(T[iQ])}) — 답을 듣기 전에 먼저 써 보세요.")
 + blanks([f"¿Sofía vive en una casa o en un piso? {B}", f"¿Hay un balcón en el piso de Mateo? {B}", f"¿Cuál es la habitación favorita de Sofía? {B}"])
 + h("최종 미션", f"Mi casa — 우리 집을 다섯 문장으로 ({fmt(T[iR])})")
 + """<table class="t mine"><tr><th>질문</th><th>패턴</th><th>나의 문장</th></tr>
<tr><td>어디에 살아요?</td><td><b>Vivo en una casa / un piso.</b></td><td></td></tr>
<tr><td>커요, 작아요?</td><td><b>Mi casa es … / Mi piso es …</b></td><td></td></tr>
<tr><td>방이 몇 개?</td><td><b>Tiene … habitaciones, un salón, …</b></td><td></td></tr>
<tr><td>내 방에는?</td><td><b>En mi habitación hay … y …</b></td><td></td></tr>
<tr><td>좋아하는 공간</td><td><b>Mi habitación favorita es … porque me gusta …</b></td><td></td></tr>
<tr><td>(보너스) 누구와?</td><td><b>Vivo con … / Vivo solo(a).</b></td><td></td></tr></table>
<div class="note y"><b>예시</b> Vivo en un piso en Ilsan. Mi piso no es grande, pero es cómodo. Tiene tres habitaciones, un salón, una cocina y dos baños. En mi habitación hay una cama, un armario y una ventana grande. Mi habitación favorita es el salón porque me gusta ver películas allí. Vivo con mi familia.</div>
""" + h("자기 점검", "이제 할 수 있나요?")
 + '<ul class="chk"><li>Vivo en una casa / un piso를 말할 수 있다.</li><li>grande · pequeño/pequeña로 집 크기를 말할 수 있다.</li><li>tiene와 hay로 집과 방에 있는 것을 말할 수 있다.</li><li>Mi habitación favorita es …와 이유를 말할 수 있다.</li><li>우리 집을 5문장 이상 말할 수 있다.</li></ul>'
 + "</section>")

# ---------- Appendix ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">APÉNDICE A</div><h1>정답</h1></div>
<div class="ans-list">
<p><b>Lesson 1</b> A: 1 pequeña · 2 pequeño · 3 un / una · 4 habitaciones / baño &nbsp;|&nbsp; B: 1 Sofía · 2 Mateo · 3 Mateo</p>
<p><b>Lesson 2</b> A: 1 tiene · 2 hay · 3 tiene / hay · 4 hay &nbsp;|&nbsp; B: 1 ✕ (no tiene balcón, hay un jardín) · 2 ✕ (es pequeño) · 3 ○ · 4 ○</p>
<p><b>Lesson 3</b> A (예): 1 una cama / un armario · 2 una ventana · 3 pequeña / es cómoda · 4 con mi familia</p>
<p><b>Lesson 4</b> 따라 말하기 (예): 1 un piso · 2 pequeña · 3 tres habitaciones y un baño · 4 la cocina · 5 mi familia &nbsp;|&nbsp; 듣기 퀴즈: 1 Sofía vive en una casa. · 2 Sí, hay un balcón en el piso de Mateo. · 3 La habitación favorita de Sofía es el salón.</p>
</div>
<div class="hd" style="margin-top:28px"><div class="k">APÉNDICE B</div><h1>집 안 한눈에 보기</h1></div>
<table class="t"><tr><th>공간</th><th>거기에 있는 것 (hay …)</th><th>거기서 하는 일</th></tr>
<tr><td>🛋️ el salón 거실</td><td>un sofá · una televisión · una mesa</td><td>Veo películas. 영화를 봐요.</td></tr>
<tr><td>🍳 la cocina 부엌</td><td>una mesa · sillas · una nevera 냉장고</td><td>Cocino y como. 요리하고 먹어요.</td></tr>
<tr><td>🛏️ la habitación 방</td><td>una cama · un armario · una ventana</td><td>Duermo y leo. 자고 책을 읽어요.</td></tr>
<tr><td>🚿 el baño 화장실</td><td>una ducha 샤워기 · un espejo 거울</td><td>Me ducho. 샤워해요.</td></tr>
<tr><td>🪴 el balcón 발코니</td><td>una silla · una planta</td><td>Tomo café. 커피를 마셔요.</td></tr>
<tr><td>🌳 el jardín 정원</td><td>plantas · flores 꽃 · un árbol 나무</td><td>Descanso. 쉬어요.</td></tr></table>
<p class="sm">'하는 일' 칸은 7주차 <b>나의 하루 일과</b>에서 배운 동사들이에요: me ducho, cocino, como, duermo. 집 소개에 한 문장씩 붙여 보세요: En la cocina <b>cocino</b> y <b>como</b>.</p>
</section>""")

voc = ['<section class="lesson vk"><div class="hd"><div class="k">APÉNDICE C</div><h1>단어장</h1><div class="s">플레이어의 \'단어장\' 탭과 같은 내용이에요. 외운 단어는 □에 체크하세요.</div></div><div class="vcols">']
for title, rows in VOCAB:
    voc.append(f'<table class="t v"><tr><th colspan="2">{e(title)}</th></tr>' + "".join(
        f'<tr><td><span class="cb"></span><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in rows) + "</table>")
voc.append("</div></section>")
P.append("".join(voc))

CSS = open(f"{work}/../book.css", encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스페인어 우리 집 교재 Ep22</title><style>{CSS}.vk .t.v{{font-size:8.2pt;margin-bottom:7px}}.vk .t.v td,.vk .t.v th{{padding:2px 6px}}</style></head><body>{"".join(P)}</body></html>')
print("ok")
