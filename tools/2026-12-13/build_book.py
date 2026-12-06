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
END = 15 * 60 + 14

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
<div class="ct"><h1>왕초보 스페인어<br>날씨 이야기</h1>
<div class="cs">Easy Spanish Podcast Ep.15 · A1 입문 · 9주차</div>
<div class="big">¿Qué tiempo hace hoy?</div>
<table class="toc">
<tr><th>시작</th><td>발음 포인트 · 날씨를 말하는 세 가지 방법 (hace · está · llueve)</td></tr>
<tr><th>LESSON 1</th><td>오늘의 날씨와 좋아하는 날씨 · Hoy hace sol · Me encanta el calor · Prefiero el fresco</td></tr>
<tr><th>LESSON 2</th><td>비 · 바람 · 계절 · Llueve · Hace viento · En invierno hace frío</td></tr>
<tr><th>LESSON 3</th><td>날씨에 따라 · Cuando llueve… · Si hace sol… · 오늘 입은 옷</td></tr>
<tr><th>LESSON 4</th><td>퀴즈 · 따라 말하기 · 우리 도시의 날씨 발표</td></tr>
<tr><th>부록</th><td>정답 · 날씨 표현 한눈에 보기 · 단어장</td></tr>
</table>
<div class="foot">함께 듣기: lkj640.github.io/carrot_spanish → 12월 13일 모임 (문장을 누르면 그 부분부터 재생, 한국어 번역 보기 지원)<br>
각 레슨 구성: 오늘의 목표 → 팟캐스트 대화 → 핵심 문법 → 단어 → 연습 문제 → 말하기 · 15분이라 1–6번 / 7–11번 구간으로 나눠 들어도 좋아요</div></div>
<div class="stripe"></div></section>""")

# ---------- intro ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">EMPEZAMOS</div><h1>시작하기 전에: 날씨를 말하는 세 가지 방법</h1></div>
<div class="note g"><b>이 교재로 공부하는 방법</b>① 레슨의 대화를 먼저 읽고 → ② 플레이어에서 해당 문장을 눌러 듣고 → ③ <b>"현재 문장 반복"</b> 기능으로 따라 말하고 → ④ 연습 문제를 풀어요. 지난주 <b>주말 이야기</b>에서 배운 me gusta, voy a, el fin de semana가 다시 나와요!</div>
""" + h("발음", "이번 에피소드에 나오는 주의할 소리") + """
<table class="t"><tr><th>글자</th><th>소리</th><th>예</th></tr>
<tr><td><b>ll</b></td><td>'y'처럼</td><td><b>ll</b>ueve 유에베 · <b>ll</b>uvia 유비아 · <b>ll</b>evar 예바르</td></tr>
<tr><td><b>ie</b> / <b>ue</b></td><td>'이에' / '우에'를 빠르게</td><td>n<b>ie</b>va 니에바 · v<b>ie</b>nto 비엔또 · invi<b>e</b>rno · ll<b>ue</b>ve</td></tr>
<tr><td><b>c + e, i</b> / <b>z</b></td><td>스페인: th / 중남미: ㅆ</td><td>ha<b>ce</b> 아세 · <b>ci</b>elo 씨엘로 · <b>ci</b>udad</td></tr>
<tr><td><b>강세</b></td><td>표시된 곳을 세게</td><td>fr<b>í</b>o · estaci<b>ó</b>n · oto<b>ñ</b>o · ver<b>a</b>no</td></tr>
</table>
""" + h("문법 0", "날씨 말하기 — hace · está · 날씨 동사") + """
<table class="t"><tr><th>형태</th><th>예</th><th>뜻</th></tr>
<tr><td><b>hace</b> + 명사</td><td>Hace <b>sol</b> · Hace <b>calor</b> · Hace <b>frío</b> · Hace <b>viento</b> · Hace <b>fresco</b></td><td>해가 나요 · 더워요 · 추워요 · 바람이 불어요 · 선선해요</td></tr>
<tr><td><b>está</b> + 형용사</td><td>Está <b>nublado</b> · El cielo está <b>azul</b></td><td>흐려요 · 하늘이 파래요</td></tr>
<tr><td>날씨 동사 그대로</td><td><b>Llueve</b> · <b>Nieva</b> · Está <b>lloviendo</b></td><td>비가 와요 · 눈이 와요 · 지금 비가 오고 있어요</td></tr></table>
<div class="two"><div class="box y"><b>'많이'는 mucho</b>
<p>Hace <b>mucho</b> calor. 아주 더워요.<br>Hace <b>mucho</b> frío. 아주 추워요.<br>Hace <b>demasiado</b> calor. 너무 더워요.</p></div>
<div class="box y"><b>주의! 'Es calor' ✗</b>
<p>날씨 hace는 영어 it's와 달리 '하다(hacer)' 동사예요. 주어 없이 <b>Hace frío.</b> 만으로 문장이 돼요. 어제는 <b>hizo</b>: Ayer hizo viento.</p></div></div>
<h2><span class="tag">등장인물</span></h2>
<p><b class="cS">Sofía</b> — 해와 더위가 좋아요. 여름엔 바다에서 수영! 비 오는 걸 집에서 보는 것도 좋아해요. · <b class="cM">Mateo</b> — 선선한 날씨와 겨울이 좋아요. 너무 더우면 잠을 못 자요. 비는 싫어요. · <b class="cT">Tú (나)</b> — 우리 도시의 날씨를 말할 청취자!</p>
</section>""")

# ---------- Lesson 1 ----------
P.append(lesson(1, rng(1, 5), "오늘의 날씨와 좋아하는 날씨", "팟캐스트 1. 오프닝 · 2. 더위를 좋아해요? · 3. 여러분 도시의 날씨 · 4. 어떤 날씨가 좋아요?",
    ["<b>¿Qué tiempo hace hoy? — Hoy hace sol / calor / frío.</b>로 오늘 날씨를 말할 수 있다.", "<b>me gusta · me encanta · prefiero · no me gusta</b>로 좋아하는 날씨를 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Muy bien también", "Sí, es verdad. Hoy hace sol", "A mí también. Hace mucho", "Sí, no hay nubes", "¿Te gusta el calor?", "Sí, me gusta el calor", "Ah, sí. A mí no me gusta", "Sí, pero a veces hace demasiado", "Me gusta cuando hace fresco", "Exacto. Me gusta el sol")
 + h("문법", "좋아하는 정도 말하기")
 + """<table class="t"><tr><th>정도</th><th>스페인어</th><th>뜻</th></tr>
<tr><td>❤️❤️</td><td>Me <b>encanta</b> el calor.</td><td>더위가 정말 좋아요.</td></tr>
<tr><td>❤️</td><td>Me <b>gusta</b> el sol.</td><td>해가 좋아요.</td></tr>
<tr><td>△</td><td><b>No</b> me gusta <b>tanto</b> el calor.</td><td>더위는 그렇게 좋아하지 않아요.</td></tr>
<tr><td>✕</td><td><b>No</b> me gusta la lluvia.</td><td>비는 싫어요.</td></tr>
<tr><td>A &gt; B</td><td><b>Prefiero</b> el tiempo fresco.</td><td>선선한 날씨가 더 좋아요.</td></tr></table>
<div class="note g"><b>Me gusta cuando + 날씨</b> Me gusta <b>cuando hace fresco</b>. 선선할 때가 좋아요. · No me gusta <b>cuando hace mucho viento</b>. 바람이 많이 불 때는 싫어요.
<br><b>ni … ni …</b> No hace <b>ni</b> mucho calor <b>ni</b> mucho frío. 너무 덥지도 너무 춥지도 않아요.</div>"""
 + h("연습 A", "그림을 보고 날씨를 쓰세요.")
 + blanks([f"☀️ Hoy {B}.", f"🥵 Hoy {B}.", f"🥶 Hoy {B}.", f"☁️ Hoy {B}.", f"🌧️ Hoy {B}."])
 + h("연습 B", "누구의 말일까요? Sofía 또는 Mateo를 쓰세요.")
 + blanks([f"Me encanta el calor. → {BS}", f"Prefiero el tiempo fresco. → {BS}", f"No puedo dormir bien con mucho calor. → {BS}"])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Qué tiempo hace hoy en tu ciudad?"), ("Sofía", "¿Te gusta el calor? ¿Qué tiempo te gusta más?"))
 + "</section>")

# ---------- Lesson 2 ----------
P.append(lesson(2, rng(5, 7), "비 · 바람 · 계절", "팟캐스트 5. 비와 바람 · 6. 계절 — 여름 vs 겨울",
    ["<b>llueve, hace viento, nieva</b>와 <b>ayer hizo …</b>로 날씨를 더 말할 수 있다.", "<b>En verano / En invierno hace …</b>로 계절의 날씨와 좋아하는 계절을 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("No mucho. La verdad", "A mí sí me gusta la lluvia", "Sí, me gusta. Es relajante", "Hoy no. Ayer hizo", "A mí tampoco", "Mm. Me gusta el verano", "Sí. En verano voy", "Yo prefiero el invierno", "Sí, pero me gusta la ropa", "En invierno me gusta estar", "Aquí en nuestra ciudad")
 + h("단어", "사계절 (las estaciones)")
 + """<table class="t"><tr><th>🌸 la primavera 봄</th><th>☀️ el verano 여름</th><th>🍂 el otoño 가을</th><th>❄️ el invierno 겨울</th></tr>
<tr><td>A veces llueve.</td><td>Hace mucho sol y hace calor.</td><td>Está nublado y llueve.</td><td>Hace frío. A veces nieva.</td></tr></table>
<div class="note g"><b>계절 앞에는 en</b> <b>En</b> verano voy a la playa. 여름에 바다에 가요. · <b>En</b> invierno me gusta estar en casa. 겨울에는 집에 있는 게 좋아요.
<br><b>A mí también / A mí tampoco</b> 긍정에 맞장구는 también, 부정에 맞장구는 tampoco: No me gusta el viento. — A mí <b>tampoco</b>. 저도 싫어요.</div>"""
 + h("연습 A", "también 또는 tampoco를 쓰세요.")
 + blanks([f"Me gusta el sol. — A mí {B}.", f"No me gusta la lluvia. — A mí {B}.", f"Me encanta la nieve. — A mí {B}."])
 + h("연습 B", "한국의 계절 날씨를 스페인어로 쓰세요.")
 + blanks([f"En verano {B}.", f"En invierno {B}.", f"En primavera {B}."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Mateo", "¿Te gusta la lluvia? ¿Y el viento?"), ("Mateo", "¿Qué estación prefieres? ¿Por qué?"))
 + "</section>")

# ---------- Lesson 3 ----------
P.append(lesson(3, rng(7, 9), "날씨에 따라 뭐 해요?", "팟캐스트 7. 우리 도시의 날씨 · 비 오면 뭐 해요? · 8. 날씨에 따른 계획과 옷",
    ["<b>Cuando llueve, …</b>로 날씨에 따라 하는 일을 말할 수 있다.", "<b>Si hace sol / Si llueve, …</b>로 계획을 세우고, 오늘 입은 옷을 <b>llevo …</b>로 말할 수 있다."])
 + h("대화", "팟캐스트에서")
 + dlg("Normalmente en mi ciudad", "Sí, lo sé. Nuestra ciudad", "Cuando llueve, ¿qué haces", "Cuando llueve, me quedo", "Yo también. Cuando llueve", "Perfecto. Sofía, hoy hace sol", "Me encanta la idea. Si hace", "Sí, pero si llueve", "Si llueve, podemos ir", "Hoy llevamos ropa ligera")
 + h("문법", "cuando (…할 때는 늘) vs si (만약 …하면)")
 + """<table class="t"><tr><th></th><th>뜻</th><th>예문</th></tr>
<tr><td><b>Cuando</b> llueve, …</td><td>비가 올 때는 (늘)</td><td>Cuando llueve, me quedo en casa. 비가 오면 집에 있어요.</td></tr>
<tr><td><b>Si</b> hace sol, …</td><td>만약 해가 나면</td><td>Si hace sol, vamos al parque. 해가 나면 공원에 가요.</td></tr>
<tr><td><b>Si</b> llueve, …</td><td>만약 비가 오면</td><td>Si llueve, podemos ir a un café. 비가 오면 카페에 갈 수 있어요.</td></tr></table>
<p class="sm">Si 뒤에는 hace, llueve처럼 평범한 현재형을 써요. (Si hiciera frío, llevaría … 는 '추웠다면 입었을 텐데'라는 높은 단계 표현이니 듣기만!)</p>"""
 + h("표현", "날씨에 맞는 옷 — llevar 입다")
 + """<table class="t"><tr><td>☀️ Si hace calor, llevo <b>ropa ligera</b>: una <b>camiseta</b>.</td><td>더우면 가벼운 옷, 티셔츠를 입어요.</td></tr>
<tr><td>❄️ Si hace frío, llevo <b>ropa de abrigo</b>: un <b>suéter</b>, un <b>abrigo</b>, una <b>bufanda</b>.</td><td>추우면 따뜻한 옷, 스웨터·코트·목도리를 해요.</td></tr></table>"""
 + h("연습 A", "문장을 완성하세요.")
 + blanks([f"Cuando llueve, yo {B}.", f"Si hace sol el fin de semana, {B}.", f"Si hace frío, llevo {B}.", f"Hoy llevo {B} porque {B}."])
 + h("말하기", "질문에 소리 내어 답하세요")
 + ask(("Sofía", "¿Qué haces cuando llueve?"), ("Mateo", "¿Qué ropa llevas hoy? ¿Por qué?"))
 + "</section>")

# ---------- Lesson 4 ----------
iQ = find("Primera pregunta")
iR = find("Y ahora, un último reto")
P.append(lesson(4, rng(9, None), "퀴즈와 우리 도시의 날씨", "팟캐스트 9. 퀴즈 · 10. 따라 말하기 (플레이어로 따라 하기) · 11. 마지막 도전",
    ["대화 내용을 기억해서 질문 5개에 대답할 수 있다.", "쉬운 문장 5~7개로 <b>우리 도시의 날씨</b>를 이어서 말할 수 있다."])
 + h("퀴즈", f"¿Recuerdan lo que dijimos? ({fmt(T[iQ])})")
 + blanks([f"¿Qué tiempo hace hoy? {B}", f"¿Qué tiempo le gusta a Sofía? {B}", f"¿Qué tiempo le gusta a Mateo? {B}", f"¿Qué hacen cuando llueve? {B}", f"¿Qué planes tienen si hace sol? {B}"])
 + h("최종 미션", f"El tiempo en mi ciudad — 우리 도시의 날씨 ({fmt(T[iR])})")
 + """<table class="t mine"><tr><th>질문</th><th>패턴</th><th>나의 문장</th></tr>
<tr><td>오늘 날씨</td><td><b>Hoy hace … / Hoy está …</b></td><td></td></tr>
<tr><td>좋아하는 날씨</td><td><b>Me gusta … / Prefiero cuando hace …</b></td><td></td></tr>
<tr><td>좋아하는 계절</td><td><b>Prefiero el … porque en … hace …</b></td><td></td></tr>
<tr><td>해가 나면</td><td><b>Cuando hace sol, …</b></td><td></td></tr>
<tr><td>비가 오면</td><td><b>Cuando llueve, …</b></td><td></td></tr>
<tr><td>오늘 입은 옷</td><td><b>Hoy llevo … porque …</b></td><td></td></tr></table>
<div class="note y"><b>예시</b> Hoy hace frío y está nublado. Me gusta el sol, pero no me gusta el calor extremo. Prefiero el otoño porque en otoño hace fresco. Cuando hace sol, camino en el parque. Cuando llueve, me quedo en casa y veo una película. Hoy llevo un abrigo y una bufanda porque hace mucho frío.</div>
""" + h("자기 점검", "이제 할 수 있나요?")
 + '<ul class="chk"><li>hace sol / calor / frío / viento / fresco를 말할 수 있다.</li><li>está nublado, llueve, nieva를 말할 수 있다.</li><li>me encanta · prefiero · no me gusta tanto로 좋아하는 날씨를 말할 수 있다.</li><li>cuando llueve / si hace sol로 날씨에 따라 하는 일을 말할 수 있다.</li><li>우리 도시의 날씨를 5문장 이상 말할 수 있다.</li></ul>'
 + "</section>")

# ---------- Appendix ----------
P.append("""<section class="lesson"><div class="hd"><div class="k">APÉNDICE A</div><h1>정답</h1></div>
<div class="ans-list">
<p><b>Lesson 1</b> A: 1 hace sol · 2 hace (mucho) calor · 3 hace (mucho) frío · 4 está nublado · 5 llueve (está lloviendo) &nbsp;|&nbsp; B: 1 Sofía · 2 Mateo · 3 Mateo</p>
<p><b>Lesson 2</b> A: 1 también · 2 tampoco · 3 también &nbsp;|&nbsp; B (예): 1 hace mucho calor · 2 hace mucho frío (a veces nieva) · 3 hace fresco (hace sol)</p>
<p><b>Lesson 3</b> A (예): 1 me quedo en casa / leo un libro · 2 vamos al parque · 3 un abrigo y una bufanda · 4 una camiseta / hace calor</p>
<p><b>Lesson 4</b> 퀴즈: 1 Hoy hace sol. · 2 Le gusta el sol y el calor. · 3 Le gusta el fresco; no le gusta el calor extremo. · 4 Se quedan en casa; el fin de semana van a un café. · 5 Van al parque.</p>
</div>
<div class="hd" style="margin-top:28px"><div class="k">APÉNDICE B</div><h1>날씨 표현 한눈에 보기</h1></div>
<table class="t"><tr><th></th><th>오늘 (현재)</th><th>어제 (과거)</th><th>내일 (계획)</th></tr>
<tr><td>☀️ 해</td><td>Hace sol.</td><td>Hizo sol.</td><td>Va a hacer sol.</td></tr>
<tr><td>🥵 더위</td><td>Hace calor.</td><td>Hizo calor.</td><td>Va a hacer calor.</td></tr>
<tr><td>🥶 추위</td><td>Hace frío.</td><td>Hizo frío.</td><td>Va a hacer frío.</td></tr>
<tr><td>💨 바람</td><td>Hace viento.</td><td>Hizo viento.</td><td>Va a hacer viento.</td></tr>
<tr><td>☁️ 흐림</td><td>Está nublado.</td><td>Estuvo nublado.</td><td>Va a estar nublado.</td></tr>
<tr><td>🌧️ 비</td><td>Llueve. / Está lloviendo.</td><td>Llovió.</td><td>Va a llover.</td></tr>
<tr><td>🌨️ 눈</td><td>Nieva. / Está nevando.</td><td>Nevó.</td><td>Va a nevar.</td></tr></table>
<p class="sm">어제·내일 칸은 보너스예요. 지난주에 배운 <b>voy a + 동사원형</b>이 날씨에서는 <b>va a + 동사원형</b>이 돼요: Mañana va a llover. 내일 비가 올 거예요.</p>
</section>""")

voc = ['<section class="lesson vk"><div class="hd"><div class="k">APÉNDICE C</div><h1>단어장</h1><div class="s">플레이어의 \'단어장\' 탭과 같은 내용이에요. 외운 단어는 □에 체크하세요.</div></div><div class="vcols">']
for title, rows in VOCAB:
    voc.append(f'<table class="t v"><tr><th colspan="2">{e(title)}</th></tr>' + "".join(
        f'<tr><td><span class="cb"></span><b>{e(a)}</b></td><td>{e(b)}</td></tr>' for a, b in rows) + "</table>")
voc.append("</div></section>")
P.append("".join(voc))

CSS = open(f"{work}/../book.css", encoding="utf-8").read()
open(out, "w", encoding="utf-8").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>스페인어 날씨 교재 Ep15</title><style>{CSS}.vk .t.v{{font-size:8.2pt;margin-bottom:7px}}.vk .t.v td,.vk .t.v th{{padding:2px 6px}}</style></head><body>{"".join(P)}</body></html>')
print("ok")
