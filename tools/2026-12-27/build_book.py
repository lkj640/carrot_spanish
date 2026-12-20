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
END = 12 * 60 + 56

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
<div class="ct"><h1>왕초보 스페인어<br>우리 학교</h1>
<div class="cs">Easy Spanish Podcast Ep.9 · A1 입문 · 11주차</div>
<div class="big">¿Cómo es tu escuela?</div>
<table class="toc">
<tr><th>시작</th><td>발음 포인트 · hay / es / tiene · gustar + 복수 (me gustan)</td></tr>
<tr><th>LESSON 1</th><td>우리 학교 묘사 · Mi escuela es grande · Hay una biblioteca · ¿Cuántos…?</td></tr>
<tr><th>LESSON 2</th><td>과목과 쉬는 시간 · Mi asignatura favorita es… · En el recreo…</td></tr>
<tr><th>LESSON 3</th><td>가방 속 물건과 학교의 하루 · Llevo… · Llego a las 8 · Hago mis deberes</td></tr>
<tr><th>LESSON 4</th><td>말하기 연습 · 듣기 퀴즈 · 우리 학교 발표</td></tr>
<tr><th>부록</th><td>정답 · 동사표 · 단어장</td></tr>
</table>
<div class="foot">함께 듣기: lkj640.github.io/carrot_spanish → 12월 27일 모임 (문장을 누르면 그 부분부터 재생, 강세 표시 · 한국어 번역 보기 지원)<br>
각 레슨 구성: 오늘의 목표 → 팟캐스트 대화 → 핵심 문법 → 단어 → 연습 문제 → 말하기 · 13분이라 1–6번 / 7–11번으로 나눠 들어도 좋아요</div></div>
<div class="stripe"></div></section>""")

# ---------- intro ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">EMPEZAMOS</div><h1>시작하기 전에: 학교를 설명하는 세 동사</h1></div>
<div class="note g"><b>이 교재로 공부하는 방법</b>① 레슨의 대화를 먼저 읽고 → ② 플레이어에서 해당 문장을 눌러 듣고 → ③ <b>"현재 문장 반복"</b> 기능으로 따라 말하고 → ④ 연습 문제를 풀어요. 10주차 <b>우리 집</b>에서 배운 hay, tiene가 이번엔 학교에서 다시 나와요!</div>
""" + h("발음", "이번 에피소드에 나오는 주의할 소리") + """
<table class="t"><tr><th>글자</th><th>소리</th><th>예</th></tr>
<tr><td><b>ch</b></td><td>'ㅊ'</td><td>mo<b>ch</b>ila 모칠라 · <b>ch</b>iste 치스떼</td></tr>
<tr><td><b>c + e, i</b> / <b>z</b></td><td>스페인: th / 중남미: ㅆ</td><td><b>ci</b>encias · lápi<b>z</b> · edu<b>ca</b>ción</td></tr>
<tr><td><b>g + e, i</b> / <b>j</b></td><td>목에서 나는 'ㅎ'</td><td>co<b>g</b>edora 꼬헤도라 · <b>j</b>uego 후에고</td></tr>
<tr><td><b>강세</b></td><td>빨간 밑줄 음절을 세게</td><td>bi-blio-<b>te</b>-ca · ma-te-<b>má</b>-ti-cas · <b>lá</b>-piz · e-du-ca-<b>ción</b></td></tr>
</table>
""" + h("문법 0-①", "hay · es · tiene — 무엇을 말할 때 쓰나요?") + """
<table class="t"><tr><th>동사</th><th>쓰임</th><th>예문</th></tr>
<tr><td><b>hay</b></td><td>…이 있어요 (존재)</td><td><b>Hay</b> una biblioteca. 도서관이 있어요. · <b>Hay</b> 20 estudiantes.</td></tr>
<tr><td><b>es</b></td><td>…해요 (모습·성격)</td><td>Mi escuela <b>es</b> grande. 우리 학교는 커요.</td></tr>
<tr><td><b>tiene</b></td><td>…을 가지고 있어요</td><td>Mi clase <b>tiene</b> ventanas grandes. 교실에 큰 창문이 있어요.</td></tr></table>
""" + h("문법 0-②", "gustar — 좋아하는 것이 여러 개면 gustan") + """
<div class="two"><div class="box y"><b>하나 → gusta</b>
<p>Me <b>gusta</b> el arte. 미술이 좋아요.<br>Me <b>gusta</b> leer. 읽는 게 좋아요.</p></div>
<div class="box y"><b>여러 개 → gustan</b>
<p>Me <b>gustan</b> las matemáticas. 수학이 좋아요.<br>Me <b>gustan</b> los libros. 책이 좋아요.</p></div></div>
<p class="sm">팟캐스트에서는 'me gusta matemáticas'처럼 편하게 말하기도 하지만, 교재에서는 바른 형태로 적었어요.</p>
<h2><span class="tag">등장인물</span></h2>
<p><b class="cM">Mateo</b> — 큰 학교, 학생 20명 반, 가르시아 선생님 · 미술 최고, 역사는 별로 · 가방이 너무 무거워요! · <b class="cS">Sofía</b> — 작지만 아늑한 학교, 교실 여덟 개 · 역사·모험 책을 좋아해요 · 7시 반에 일찍 도착 · <b class="cT">Tú (나)</b> — 우리 학교를 소개할 청취자!</p>
</section>""")

# ---------- Lesson 1 ----------
P.append(lesson(1, rng(1, 4), "우리 학교 묘사하기", "팟캐스트 1. 오프닝 · 2. 마테오의 학교 · 3. 소피아의 학교",
    ["<b>Mi escuela es … · Hay … · Tiene …</b>로 학교와 교실을 설명할 수 있다.", "<b>¿Cuántos estudiantes hay? — Hay 20.</b>처럼 수를 묻고 답할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Sí. Me gusta mi escuela", "¿Tu escuela es grande? ¿Cómo", "Mi escuela es grande. Tiene", "Hay muchas aulas", "Mi clase es luminosa", "Sillas cómodas", "En mi clase hay 20", "Mi profesor se llama", "Mi escuela no es tan grande", "Significa que es cómoda", "En mi escuela hay ocho")
 + h("문법", "비교하기 — más · tan … como")
 + """<table class="t"><tr><th>형태</th><th>예문</th><th>뜻</th></tr>
<tr><td><b>más</b> + 형용사</td><td>Mi escuela es <b>más pequeña</b>.</td><td>우리 학교는 더 작아요.</td></tr>
<tr><td><b>no tan</b> + 형용사 + <b>como</b></td><td>No es <b>tan grande como</b> la tuya.</td><td>당신 학교만큼 크지 않아요.</td></tr>
<tr><td>la mía / la tuya</td><td><b>La mía</b> tiene más.</td><td>내 것(우리 학교)은 더 많아요.</td></tr></table>
<div class="note g"><b>형용사는 명사와 짝 맞추기</b> la escuela grand<b>e</b> · la clase luminos<b>a</b> · las sillas cómod<b>as</b> · los libros pesad<b>os</b></div>"""
 + h("연습 A", "hay, es, tiene 중 알맞은 것을 쓰세요.")
 + blanks([f"En mi escuela {BS} una biblioteca grande.", f"Mi clase {BS} luminosa.", f"Mi clase {BS} ventanas grandes.", f"En mi clase {BS} 20 estudiantes.", f"Mi profesor {BS} muy amable."])
 + h("연습 B", "형용사를 알맞게 바꾸세요.")
 + blanks([f"Las sillas son (cómodo) {B}.", f"Mi escuela es (pequeño) {B}.", f"Los libros son (pesado) {B}."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Cómo es tu escuela? ¿Qué hay en tu escuela?"), ("Sofía", "¿Cuántos estudiantes hay en tu clase?"))
 + "</section>")

# ---------- Lesson 2 ----------
P.append(lesson(2, rng(4, 6), "과목과 쉬는 시간", "팟캐스트 4. 좋아하는 과목 · 5. 쉬는 시간과 친구",
    ["과목 이름과 <b>Mi asignatura favorita es …</b>로 좋아하는 과목을 말할 수 있다.", "<b>En el recreo hablo / juego …</b>로 쉬는 시간에 하는 일을 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("¿No te gusta la historia?", "Mi asignatura favorita es arte", "Arte. A mí también", "¿Y las matemáticas?", "Sí, son importantes", "Tengo español", "¿Educación física?", "En el recreo hablo", "Sí, tengo muchos amigos y mis", "A veces jugamos")
 + h("단어", "과목 (las asignaturas)")
 + """<table class="t"><tr><td>🇪🇸 el español 스페인어</td><td>➗ las matemáticas 수학</td><td>🔬 las ciencias 과학</td><td>🇬🇧 el inglés 영어</td></tr>
<tr><td>🏛️ la historia 역사</td><td>🎨 el arte 미술</td><td>🎵 la música 음악</td><td>⚽ la educación física 체육</td></tr></table>
<div class="note g"><b>A mí también / A mí no</b> Me gusta el arte. — <b>A mí también.</b> 저도요. · No me gusta la historia. — <b>A mí tampoco.</b> 저도 안 좋아해요.
<br><b>우리(nosotros)</b> jugamos 우리는 놀아요 · leemos 우리는 읽어요 · hablamos 우리는 이야기해요</div>"""
 + h("연습 A", "gusta 또는 gustan을 쓰세요.")
 + blanks([f"Me {BS} el arte.", f"Me {BS} las matemáticas.", f"No me {BS} la historia.", f"Me {BS} los libros de aventuras."])
 + h("연습 B", "누가 한 말일까요? Sofía 또는 Mateo를 쓰세요.")
 + blanks([f"Mi asignatura favorita es arte. → {BS}", f"Me gusta leer libros de historia. → {BS}", f"Mi amigo Juan siempre tiene un chiste. → {BS}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Cuál es tu asignatura favorita? ¿Qué no te gusta?"), ("Mateo", "¿Qué haces en el recreo?"))
 + "</section>")

# ---------- Lesson 3 ----------
P.append(lesson(3, rng(6, 8), "가방 속 물건과 학교의 하루", "팟캐스트 6. 가방 속 물건 · 7. 학교의 하루",
    ["<b>Llevo … · En mi mochila tengo …</b>로 가방 속 물건을 말할 수 있다.", "<b>Llego · entro · me siento · vuelvo · hago</b>로 학교의 하루를 순서대로 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Oh, pobre Mateo", "Llevo mis cuadernos", "Me encanta el queso", "Por la mañana llego", "Yo llego un poco antes", "Para hablar con mis amigos", "Ah, sí. Después de llegar", "Después de las clases tenemos", "Por la tarde vuelvo")
 + h("문법", "학교의 하루 — 나(yo) 동사")
 + """<table class="t"><tr><th>순서</th><th>스페인어</th><th>뜻</th></tr>
<tr><td>①</td><td><b>Llego</b> a la escuela a las 8.</td><td>8시에 학교에 도착해요.</td></tr>
<tr><td>②</td><td><b>Entro</b> en clase. <b>Me siento</b> en mi silla.</td><td>교실에 들어가서 의자에 앉아요.</td></tr>
<tr><td>③</td><td><b>Estudio</b> español y luego matemáticas.</td><td>스페인어를, 그다음에 수학을 공부해요.</td></tr>
<tr><td>④</td><td>En el recreo <b>juego</b> en el patio.</td><td>쉬는 시간에 운동장에서 놀아요.</td></tr>
<tr><td>⑤</td><td>Por la tarde <b>vuelvo</b> a casa y <b>hago</b> mis deberes.</td><td>오후에 집에 와서 숙제를 해요.</td></tr></table>
<p class="sm">jugar → <b>juego</b> (u → ue), volver → <b>vuelvo</b> (o → ue), sentarse → <b>me siento</b> (e → ie), hacer → <b>hago</b>. 7주차 하루 일과와 같은 모양이에요!</p>"""
 + h("연습 A", "가방 속 물건을 스페인어로 쓰세요.")
 + blanks([f"📓 un {B}", f"✏️ un {B}", f"👝 un {B}", f"🥪 un {B}"])
 + h("연습 B", "동사를 yo 형태로 바꾸세요.")
 + blanks([f"(llegar) {BS} a la escuela a las nueve.", f"(jugar) {BS} con mis amigos.", f"(volver) {BS} a casa a las cuatro.", f"(hacer) {BS} mis deberes."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Qué llevas en tu mochila?"), ("Mateo", "¿A qué hora llegas a la escuela? ¿Qué haces por la tarde?"))
 + "</section>")

# ---------- Lesson 4 ----------
iQ = find("¿Has escuchado bien?")
iR = find("Intenta describir")
P.append(lesson(4, rng(8, None), "말하기 연습과 우리 학교 발표", "팟캐스트 8. 여러분 차례 · 9. 듣기 퀴즈 · 10. 단어 복습 · 11. 마지막 도전",
    ["<b>Mi escuela es … · Mi clase es … · Me gusta … · Mi asignatura favorita es …</b>로 대답할 수 있다.", "쉬운 문장 5~7개로 <b>우리 학교</b>를 이어서 말할 수 있다."])
 + h("따라 말하기", "팟캐스트가 주는 문장 틀")
 + """<table class="t"><tr><th>문장 틀</th><th>예</th></tr>
<tr><td><b>Mi escuela es …</b></td><td>Mi escuela es grande. / Mi escuela es pequeña.</td></tr>
<tr><td><b>Mi clase es …</b></td><td>Mi clase es luminosa. / Mi clase es bonita.</td></tr>
<tr><td><b>Me gusta … / No me gusta …</b></td><td>Me gusta el español. / No me gusta la historia.</td></tr>
<tr><td><b>Mi asignatura favorita es …</b></td><td>Mi asignatura favorita es la música.</td></tr>
<tr><td><b>En mi mochila tengo …</b></td><td>En mi mochila tengo un cuaderno y un lápiz.</td></tr></table>"""
 + h("퀴즈", f"¿Qué asignatura no le gusta a Mateo? ({fmt(T[iQ])})")
 + blanks([f"¿Qué asignatura no le gusta a Mateo? {B}", f"¿Cómo se llama el profesor de Mateo? {B}", f"¿Cuántas aulas hay en la escuela de Sofía? {B}", f"¿Qué bocadillo lleva Mateo? {B}"])
 + h("최종 미션", f"Mi escuela — 우리 학교 ({fmt(T[iR])})")
 + """<table class="t mine"><tr><th>질문</th><th>패턴</th><th>나의 문장</th></tr>
<tr><td>학교 모습</td><td><b>Mi escuela es … y tiene …</b></td><td></td></tr>
<tr><td>학교에 있는 것</td><td><b>En mi escuela hay …</b></td><td></td></tr>
<tr><td>우리 반</td><td><b>En mi clase hay … estudiantes.</b></td><td></td></tr>
<tr><td>선생님</td><td><b>Mi profesor/a se llama … Es …</b></td><td></td></tr>
<tr><td>과목</td><td><b>Mi asignatura favorita es … No me gusta …</b></td><td></td></tr>
<tr><td>쉬는 시간</td><td><b>En el recreo …</b></td><td></td></tr></table>
<div class="note y"><b>예시</b> Mi escuela es pequeña, pero muy acogedora. En mi escuela hay una biblioteca y un patio. En mi clase hay 25 estudiantes. Mi profesora se llama Kim. Es muy simpática. Mi asignatura favorita es la música, pero no me gustan las matemáticas. En el recreo hablo con mis amigos.</div>
<p class="sm">학생이 아니라면 지금 다니는 회사나 예전 학교로 말해도 좋아요: Mi escuela era… (예전 학교는 …였어요)</p>
""" + h("자기 점검", "이제 할 수 있나요?")
 + '<ul class="chk"><li>hay · es · tiene로 학교를 설명할 수 있다.</li><li>과목 8개를 스페인어로 말할 수 있다.</li><li>me gusta / me gustan을 구별해서 쓸 수 있다.</li><li>가방 속 물건 4개 이상을 말할 수 있다.</li><li>llego · me siento · juego · vuelvo · hago로 학교의 하루를 말할 수 있다.</li></ul>'
 + "</section>")

# ---------- Appendix ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">APÉNDICE A</div><h1>정답</h1></div>
<div class="ans-list">
<p><b>Lesson 1</b> A: 1 hay · 2 es · 3 tiene · 4 hay · 5 es &nbsp;|&nbsp; B: 1 cómodas · 2 pequeña · 3 pesados</p>
<p><b>Lesson 2</b> A: 1 gusta · 2 gustan · 3 gusta · 4 gustan &nbsp;|&nbsp; B: 1 Mateo · 2 Sofía · 3 Mateo</p>
<p><b>Lesson 3</b> A: 1 cuaderno · 2 lápiz · 3 estuche · 4 bocadillo &nbsp;|&nbsp; B: 1 Llego · 2 Juego · 3 Vuelvo · 4 Hago</p>
<p><b>Lesson 4</b> 퀴즈: 1 La historia. · 2 Se llama señor García. · 3 Hay ocho aulas. · 4 Un bocadillo de queso.</p>
</div>
<div class="hd" style="margin-top:28px"><div class="k">APÉNDICE B</div><h1>동사표 한눈에 보기</h1></div>
<table class="t"><tr><th>동사</th><th>yo</th><th>tú</th><th>él / ella</th><th>nosotros</th></tr>
<tr><td>llegar 도착하다</td><td>llego</td><td>llegas</td><td>llega</td><td>llegamos</td></tr>
<tr><td>llevar 가지고 다니다</td><td>llevo</td><td>llevas</td><td>lleva</td><td>llevamos</td></tr>
<tr><td>jugar 놀다</td><td><b>juego</b></td><td><b>juegas</b></td><td><b>juega</b></td><td>jugamos</td></tr>
<tr><td>volver 돌아가다</td><td><b>vuelvo</b></td><td><b>vuelves</b></td><td><b>vuelve</b></td><td>volvemos</td></tr>
<tr><td>sentarse 앉다</td><td>me <b>siento</b></td><td>te <b>sientas</b></td><td>se <b>sienta</b></td><td>nos sentamos</td></tr>
<tr><td>hacer 하다</td><td><b>hago</b></td><td>haces</td><td>hace</td><td>hacemos</td></tr>
<tr><td>tener 가지다</td><td><b>tengo</b></td><td><b>tienes</b></td><td><b>tiene</b></td><td>tenemos</td></tr></table>
<p class="sm">굵은 글씨는 모양이 바뀌는 형태예요. nosotros에서는 모음이 바뀌지 않아요.</p>
</section>""")

voc = ['<section class="lesson vk"><div class="hd"><div class="k">APÉNDICE C</div><h1>단어장</h1><div class="s">플레이어의 \'단어장\' 탭과 같은 내용이에요. 외운 단어는 □에 체크하세요.</div></div><div class="vcols">']
for title, rows in VOCAB:
    voc.append(f'<table class="t v"><tr><th colspan="2">{e(title)}</th></tr>' + "".join(
        f'<tr><td><span class="cb"></span><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in rows) + "</table>")
voc.append("</div></section>")
P.append("".join(voc))

CSS = open(f"{work}/../book.css", encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스페인어 우리 학교 교재 Ep9</title><style>{CSS}.vk .t.v{{font-size:8.2pt;margin-bottom:7px}}.vk .t.v td,.vk .t.v th{{padding:2px 6px}}</style></head><body>{"".join(P)}</body></html>')
print("ok")
