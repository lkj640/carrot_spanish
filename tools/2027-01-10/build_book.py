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
END = 14 * 60 + 20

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
<div class="ct"><h1>왕초보 스페인어<br>좋아하는 동물</h1>
<div class="cs">Easy Spanish Podcast Ep.10 · A1 입문 · 13주차</div>
<div class="big">¿Cuál es tu animal favorito?</div>
<table class="toc">
<tr><th>시작</th><td>발음 포인트 · el / los · 동물 묘사하는 형용사</td></tr>
<tr><th>LESSON 1</th><td>좋아하는 동물과 이유 · Me gusta porque es… · Vive en… · Come…</td></tr>
<tr><th>LESSON 2</th><td>우리 집 반려동물 · Tengo un perro · Es de color marrón · Le doy comida</td></tr>
<tr><th>LESSON 3</th><td>동물 비교하기 · más tranquilo · salvaje / doméstico · ¿Te gusta el león?</td></tr>
<tr><th>LESSON 4</th><td>말하기 연습 · 듣기 퀴즈 · 좋아하는 동물 발표</td></tr>
<tr><th>부록</th><td>정답 · 동사표 · 단어장</td></tr>
</table>
<div class="foot">함께 듣기: lkj640.github.io/carrot_spanish → 1월 10일 모임 (문장을 누르면 그 부분부터 재생, 강세 표시 · 한국어 번역 보기 지원)<br>
각 레슨 구성: 오늘의 목표 → 팟캐스트 대화 → 핵심 문법 → 연습 문제 → 말하기 · 14분이라 1–5번 / 6–12번으로 나눠 들어도 좋아요</div></div>
<div class="stripe"></div></section>""")

P.append("""<section class="lesson"><div class="hd"><div class="k">EMPEZAMOS</div><h1>시작하기 전에: 동물을 설명하는 말</h1></div>
<div class="note g"><b>이 교재로 공부하는 방법</b>① 레슨의 대화를 먼저 읽고 → ② 플레이어에서 해당 문장을 눌러 듣고 → ③ <b>"Repetir la frase"</b>(현재 문장 반복)로 따라 말하고 → ④ 연습 문제를 풀어요. 지난주 <b>취미</b>에서 배운 porque(왜냐하면)를 이번에도 써요!</div>
""" + h("발음", "이번 에피소드에 나오는 주의할 소리") + """
<table class="t"><tr><th>글자</th><th>소리</th><th>예</th></tr>
<tr><td><b>rr</b> / 단어 첫 <b>r</b></td><td>혀를 여러 번 떨기</td><td>pe<b>rr</b>o 뻬로 · ma<b>rr</b>ón 마론 · <b>r</b>ápido 라삐도</td></tr>
<tr><td><b>j</b></td><td>목에서 나는 'ㅎ'</td><td>cone<b>j</b>o 꼬네호 · pá<b>j</b>aro 빠하로</td></tr>
<tr><td><b>ll</b></td><td>'ㅈ/야' 사이 소리</td><td>caba<b>ll</b>o 까바요 · ba<b>ll</b>ena 바예나</td></tr>
<tr><td><b>강세</b></td><td>빨간 밑줄 음절을 세게</td><td>del<b>fín</b> · le<b>ón</b> · <b>pá</b>jaro · ele<b>fan</b>te</td></tr>
</table>
""" + h("문법 0-①", "하나 → 여럿 (el / los)") + """
<table class="t"><tr><th>끝소리</th><th>여럿일 때</th><th>예</th></tr>
<tr><td>모음</td><td>+ <b>s</b></td><td>el perro → <b>los</b> perro<b>s</b> · el gato → <b>los</b> gato<b>s</b></td></tr>
<tr><td>자음</td><td>+ <b>es</b></td><td>el delfín → <b>los</b> delfin<b>es</b> · el león → <b>los</b> leon<b>es</b> (강세 부호가 사라져요)</td></tr>
<tr><td>z</td><td>z → <b>ces</b></td><td>el pez → <b>los</b> pe<b>ces</b></td></tr></table>
""" + h("문법 0-②", "좋아하는 동물 말하기") + """
<div class="two"><div class="box y"><b>한 종류를 대표로 → gusta</b>
<p>Me <b>gusta el</b> caballo.<br>말을 좋아해요.</p></div>
<div class="box y"><b>여러 마리로 → gustan / encantan</b>
<p>Me <b>gustan los</b> gatos. 고양이를 좋아해요.<br>Me <b>encantan los</b> perros. 개를 정말 좋아해요.</p></div></div>
<h2><span class="tag">등장인물</span></h2>
<p><b class="cS">Sofía</b> — 돌고래를 제일 좋아해요 · 작은 아파트에 살아요 · 고양이, 토끼, 작은 개를 키우고 싶어요 · <b class="cM">Mateo</b> — 개를 제일 좋아해요 · 갈색 큰 개 맥스를 키워요 · 말 타기를 좋아해요 · <b class="cT">Tú (나)</b> — 좋아하는 동물을 소개할 청취자!</p>
</section>""")

P.append(lesson(1, rng(1, 4), "좋아하는 동물과 이유", "팟캐스트 1. Introducción · 2. El delfín · 3. El perro",
    ["<b>Mi animal favorito es … Me gusta porque es …</b>로 좋아하는 동물과 이유를 말할 수 있다.", "<b>¿Dónde vive? · ¿Qué come?</b>를 묻고 답할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("¿Sí? ¿Cuál es tu animal", "Mi animal favorito es el delfín", "Me gusta el delfín porque", "Sí, los delfines son bonitos", "El delfín vive en el mar", "Es un animal grande", "El delfín come peces", "Mi animal favorito es el perro", "Me gusta el perro porque", "Sí, los perros son leales")
 + h("문법", "동물을 설명하는 네 문장")
 + """<table class="t"><tr><th>질문</th><th>대답</th><th>뜻</th></tr>
<tr><td>¿Por qué te gusta?</td><td>Me gusta <b>porque es</b> inteligente.</td><td>똑똑해서 좋아요.</td></tr>
<tr><td>¿Cómo es?</td><td><b>Es</b> grande y rápido.</td><td>크고 빨라요.</td></tr>
<tr><td>¿Dónde vive?</td><td><b>Vive en</b> el mar.</td><td>바다에 살아요.</td></tr>
<tr><td>¿Qué come?</td><td><b>Come</b> peces.</td><td>물고기를 먹어요.</td></tr></table>
<div class="note g"><b>pez와 pescado</b> 살아 있는 물고기는 <b>el pez</b>(los peces), 음식으로 먹는 생선은 <b>el pescado</b>예요.</div>"""
 + h("연습 A", "여럿으로 바꾸세요.")
 + blanks([f"el perro → los {BS}", f"el delfín → los {BS}", f"el pez → los {BS}"])
 + h("연습 B", "es, vive, come 중 알맞은 것을 쓰세요.")
 + blanks([f"El delfín {BS} en el mar.", f"El delfín {BS} muy inteligente.", f"El delfín {BS} peces pequeños."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Mateo", "¿Cuál es tu animal favorito? ¿Por qué te gusta?"), ("Sofía", "¿Dónde vive? ¿Qué come?"))
 + "</section>")

P.append(lesson(2, rng(4, 6), "우리 집 반려동물", "팟캐스트 4. Max, el perro de Mateo · 5. ¿Perro o gato?",
    ["<b>Tengo un perro. Se llama …</b>로 반려동물을 소개할 수 있다.", "<b>Quiero tener …</b>로 키우고 싶은 동물을 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Sí, tengo un perro", "¡Qué nombre tan bonito!", "Max es un perro grande", "Max es de color marrón", "Max come comida", "Sí, lo cuido mucho", "Ah, yo quiero tener un perro", "Ah, entiendo. Un perro", "Sí, quizás un perro", "¡Muy independientes!")
 + h("문법", "반려동물 소개하기")
 + """<table class="t"><tr><th>내용</th><th>문장</th><th>뜻</th></tr>
<tr><td>이름</td><td><b>Se llama</b> Max. / <b>Su nombre es</b> Max.</td><td>이름은 맥스예요.</td></tr>
<tr><td>색</td><td><b>Es de color</b> marrón / blanco / negro.</td><td>갈색 / 흰색 / 검은색이에요.</td></tr>
<tr><td>털</td><td><b>Tiene el pelo</b> corto / largo.</td><td>털이 짧아요 / 길어요.</td></tr>
<tr><td>돌보기</td><td><b>Le doy</b> comida y agua.</td><td>밥과 물을 줘요.</td></tr></table>
<div class="note g"><b>lo와 le</b> <b>Lo</b> cuido. 그 아이를 돌봐요. · <b>Le</b> doy agua. 그 아이에게 물을 줘요. — 지금은 통째로 외워도 충분해요!
<br><b>querer + tener</b> Tengo un gato. 고양이를 키워요. → <b>Quiero tener</b> un gato. 고양이를 키우고 싶어요.</div>"""
 + h("연습 A", "맥스에 대한 설명이에요. 빈칸을 채우세요.")
 + blanks([f"Su nombre {BS} Max.", f"Es de color {BS}.", f"Tiene el pelo {BS}.", f"Es grande, fuerte y {BS}."])
 + h("연습 B", "맞으면 V(verdadero), 틀리면 F(falso)를 쓰세요.")
 + blanks([f"Sofía vive en una casa grande. {BS}", f"La hermana de Sofía tiene un gato. {BS}", f"Mateo camina con Max todos los días. {BS}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Tienes un animal en casa? ¿Cómo es?"), ("Mateo", "¿Qué animal quieres tener?"))
 + "</section>")

P.append(lesson(3, rng(6, 10), "여러 동물 비교하기", "팟캐스트 6. El caballo, el elefante y el león · 7. El conejo · 8. El oso, el mono y los pájaros · 9. ¿Qué animal quieres tener?",
    ["동물 이름 10개와 <b>grande · fuerte · rápido · tranquilo</b> 같은 형용사를 말할 수 있다.", "<b>Prefiero … más tranquilos</b>로 더 좋아하는 것을 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Hm, me gustan muchos animales", "Sí, es muy grande y es rápido", "Sí, es el animal terrestre", "El león es un animal salvaje", "Prefiero animales más", "Sí, me gustan mucho los conejos", "Es una diferencia grande", "El oso es fuerte", "El mono es divertido", "Mm. Me gustan los pájaros")
 + h("단어", "동물 (los animales)")
 + """<table class="t"><tr><td>🐶 el perro 개</td><td>🐱 el gato 고양이</td><td>🐰 el conejo 토끼</td><td>🐦 el pájaro 새</td></tr>
<tr><td>🐴 el caballo 말</td><td>🐘 el elefante 코끼리</td><td>🦁 el león 사자</td><td>🐻 el oso 곰</td></tr>
<tr><td>🐵 el mono 원숭이</td><td>🐟 el pez 물고기</td><td>🐬 el delfín 돌고래</td><td>🐳 la ballena 고래</td></tr></table>"""
 + h("문법", "비교하기 — más · tan … como · el más")
 + """<table class="t"><tr><td><b>más</b> … que</td><td>El perro es <b>más</b> grande <b>que</b> el conejo.</td><td>개는 토끼보다 커요.</td></tr>
<tr><td>no es <b>tan</b> … <b>como</b></td><td>El delfín <b>no es tan</b> grande <b>como</b> la ballena.</td><td>돌고래는 고래만큼 크지 않아요.</td></tr>
<tr><td><b>el … más</b></td><td>Es <b>el animal</b> terrestre <b>más</b> grande.</td><td>땅에서 제일 큰 동물이에요.</td></tr></table>"""
 + h("연습 A", "어떤 동물일까요?")
 + blanks([f"Es el rey de la selva. → {BS}", f"Es enorme y vive en África y en Asia. → {BS}", f"Es pequeño y suave. → {BS}", f"Cantan bonito y tienen colores bonitos. → {BS}"])
 + h("연습 B", "más 또는 tan을 쓰세요.")
 + blanks([f"El elefante es {BS} grande que el caballo.", f"El gato no es {BS} grande como el león."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Te gustan los perros o los gatos? ¿Por qué?"), ("Mateo", "¿Qué otros animales te gustan?"))
 + "</section>")

iQ = find("¿Preparado?")
iR = find("Ahora intenta crear")
P.append(lesson(4, rng(10, None), "말하기 연습과 좋아하는 동물 발표", "팟캐스트 10. Repite conmigo · 11. Cinco preguntas · 12. Repaso y despedida",
    ["팟캐스트의 문장 틀 여섯 개를 내 이야기로 바꿀 수 있다.", "쉬운 문장 5~6개로 <b>좋아하는 동물</b>을 이어서 말할 수 있다."])
 + h("퀴즈", f"다섯 가지 질문 ({fmt(T[iQ])})")
 + blanks([f"¿Cuál es el animal favorito de Sofía? {B}", f"¿Qué animal quiere tener Sofía en casa? {B}", f"¿Dónde vive el animal favorito de Sofía? {B}", f"¿Qué animal tiene Mateo en casa? {B}", f"¿Cómo se llama el perro de Mateo? {B}"])
 + h("최종 미션", f"Mi animal favorito — 좋아하는 동물 ({fmt(T[iR])})")
 + """<table class="t mine"><tr><th>질문</th><th>패턴</th><th>나의 문장</th></tr>
<tr><td>좋아하는 동물</td><td><b>Mi animal favorito es …</b></td><td></td></tr>
<tr><td>이유</td><td><b>Me gusta porque es …</b></td><td></td></tr>
<tr><td>모습</td><td><b>Es … y tiene …</b></td><td></td></tr>
<tr><td>사는 곳 · 먹이</td><td><b>Vive en … Come …</b></td><td></td></tr>
<tr><td>키우는 / 키우고 싶은 동물</td><td><b>Tengo … / Quiero tener …</b></td><td></td></tr></table>
<div class="note y"><b>예시</b> Mi animal favorito es el gato. Me gusta porque es tranquilo y muy bonito. Es pequeño y tiene el pelo suave. Vive en casa. Come pescado y comida para gatos. No tengo un gato, pero quiero tener uno.</div>
<p class="sm">La práctica hace al maestro. 연습이 달인을 만들어요. — 이번 에피소드의 마지막 속담도 외워 보세요!</p>
""" + h("자기 점검", "이제 할 수 있나요?")
 + '<ul class="chk"><li>동물 이름 10개를 el / la와 함께 말할 수 있다.</li><li>porque es …로 좋아하는 이유를 말할 수 있다.</li><li>vive en · come으로 동물을 설명할 수 있다.</li><li>tengo와 quiero tener를 구별해서 쓸 수 있다.</li></ul>'
 + "</section>")

P.append("""<section class="lesson"><div class="hd"><div class="k">APÉNDICE A</div><h1>정답</h1></div>
<div class="ans-list">
<p><b>Lesson 1</b> A: 1 perros · 2 delfines · 3 peces &nbsp;|&nbsp; B: 1 vive · 2 es · 3 come</p>
<p><b>Lesson 2</b> A: 1 es · 2 marrón · 3 corto · 4 rápido &nbsp;|&nbsp; B: 1 F (작은 아파트) · 2 V · 3 V</p>
<p><b>Lesson 3</b> A: 1 el león · 2 el elefante · 3 el conejo · 4 los pájaros &nbsp;|&nbsp; B: 1 más · 2 tan</p>
<p><b>Lesson 4</b> 퀴즈: 1 El delfín. · 2 Un gato, un conejo o un perro pequeño. · 3 En el mar. · 4 Un perro. · 5 Max.</p>
</div>
<div class="hd" style="margin-top:28px"><div class="k">APÉNDICE B</div><h1>동사표 한눈에 보기</h1></div>
<table class="t"><tr><th>동사</th><th>yo</th><th>tú</th><th>él / ella</th><th>nosotros</th></tr>
<tr><td>vivir 살다</td><td>vivo</td><td>vives</td><td>vive</td><td>vivimos</td></tr>
<tr><td>comer 먹다</td><td>como</td><td>comes</td><td>come</td><td>comemos</td></tr>
<tr><td>nadar 수영하다</td><td>nado</td><td>nadas</td><td>nada</td><td>nadamos</td></tr>
<tr><td>cuidar 돌보다</td><td>cuido</td><td>cuidas</td><td>cuida</td><td>cuidamos</td></tr>
<tr><td>tener 가지다</td><td><b>tengo</b></td><td><b>tienes</b></td><td><b>tiene</b></td><td>tenemos</td></tr>
<tr><td>querer 원하다</td><td><b>quiero</b></td><td><b>quieres</b></td><td><b>quiere</b></td><td>queremos</td></tr>
<tr><td>dar 주다</td><td><b>doy</b></td><td>das</td><td>da</td><td>damos</td></tr></table>
<p class="sm">굵은 글씨는 모양이 바뀌는 형태예요. nosotros에서는 모음이 바뀌지 않아요.</p>
</section>""")

voc = ['<section class="lesson vk"><div class="hd"><div class="k">APÉNDICE C</div><h1>단어장</h1><div class="s">플레이어의 \'단어장\' 탭과 같은 내용이에요. 외운 단어는 □에 체크하세요.</div></div><div class="vcols">']
for title, rows in VOCAB:
    voc.append(f'<table class="t v"><tr><th colspan="2">{e(title)}</th></tr>' + "".join(
        f'<tr><td><span class="cb"></span><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in rows) + "</table>")
voc.append("</div></section>")
P.append("".join(voc))

CSS = open(f"{work}/../book.css", encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스페인어 동물 교재 Ep10</title><style>{CSS}.vk .t.v{{font-size:8.2pt;margin-bottom:7px}}.vk .t.v td,.vk .t.v th{{padding:2px 6px}}</style></head><body>{"".join(P)}</body></html>')
print("ok")
