(async () => {
  const { esc, cap, fmtDate, store, load } = CS;
  const $ = id => document.getElementById(id);
  const fmt = t => { t = Math.max(0, t | 0); return (t / 60 | 0) + ":" + String(t % 60).padStart(2, "0"); };

  // ---------- 모임 정보 ----------
  const site = await load().catch(() => null);
  const date = new URLSearchParams(location.search).get("d");
  const qs = new URLSearchParams(location.search);
  const mm = site && site.meetings.find(x => x.date === date);
  // 추가 자료: meeting.html?d=날짜&x=자료id → meetings/<날짜>/<자료id>/data.json
  const ex = mm && qs.get("x") ? (mm.extras || []).find(e => e.id === qs.get("x")) : null;
  const m = ex ? { date: mm.date, ep: mm.ep, ...ex } : mm;
  if (!m || (qs.get("x") && !ex)) { $("hero").innerHTML = '<h1>No encontramos esta reunión</h1><p><a href="./">Volver al inicio</a></p>'; document.querySelectorAll(".pane,.bar,.tabs").forEach(e => e.remove()); return; }
  const base = `meetings/${m.date}/` + (ex ? ex.id + "/" : "");
  const channel = m.channel || "Easy Spanish Podcast";
  document.title = `${m.title} · ${fmtDate(m.date)} · Club de español Danggeun`;
  $("ttl").textContent = `${cap(fmtDate(m.date))} · ` + (ex ? `Material ${mm.extras.indexOf(ex) + 2}` : `Ep.${m.ep}`);
  // 같은 모임의 자료(본 자료 + 추가 자료) 사이를 오가는 버튼
  const mats = mm.extras && mm.extras.length ? [{ href: `meeting.html?d=${mm.date}`, on: !ex, label: `${mm.emoji || ""} Material 1 · Ep.${mm.ep}` },
    ...mm.extras.map((e, i) => ({ href: `meeting.html?d=${mm.date}&x=${encodeURIComponent(e.id)}`, on: ex === e, label: `${e.emoji || "📎"} Material ${i + 2}${e.short ? " · " + e.short : ""}` }))] : [];
  $("hero").innerHTML = `<span class="chip yel">${esc(channel)}${ex ? "" : " · Ep." + esc(m.ep)} · ${esc(m.level || "A1")}${m.duration ? " · " + esc(m.duration) : ""}</span>
    <h1>${esc(m.emoji || "")} ${esc(m.title)}</h1><div class="es">${ES.html(m.es || "")}</div>
    ${mats.length ? `<nav class="mats">${mats.map(x => `<a href="${x.href}"${x.on ? ' aria-current="page"' : ""}>${esc(x.label)}</a>`).join("")}</nav>` : ""}`;
  // 교재가 없는 자료는 교재 탭을 숨겨요.
  if (!m.pdf && !m.workbookHtml && !m.pages) document.querySelector('.tabs [data-tab="book"]').remove();

  // ---------- 탭 ----------
  const tabs = [...document.querySelectorAll(".tabs button")];
  function showTab(name) {
    if (!tabs.some(b => b.dataset.tab === name)) name = "listen";
    tabs.forEach(b => b.setAttribute("aria-selected", b.dataset.tab === name));
    document.querySelectorAll(".pane").forEach(p => p.classList.toggle("on", p.id === "pane-" + name));
    if (name === "book") loadBook();
    window.scrollTo(0, 0);
  }
  tabs.forEach(b => b.onclick = () => { history.replaceState(null, "", "#" + b.dataset.tab); showTab(b.dataset.tab); });
  window.addEventListener("hashchange", () => showTab(location.hash.slice(1)));

  // ---------- 대본 ----------
  const data = await fetch(base + "data.json").then(r => r.json());
  const who = Object.assign({ S: "Sofía", M: "Mateo" }, data.speakers);
  let html = "", opts = '<option value="">📍 Ir a una sección…</option>', n = 0;
  data.sections.forEach((s, si) => {
    html += `<h2 class="secT" id="sec${si}">${esc(s.title)}</h2>`;
    opts += `<option value="${si}">${esc(s.title)}</option>`;
    for (const l of s.lines) {
      html += `<div class="line ${l.s}" data-i="${n++}" data-t="${l.t}"><div class="who">${esc(who[l.s] || l.s)}<span class="ts">${fmt(l.t)}</span></div>
        <div class="txt"><div class="es">${ES.html(l.es)}</div><div class="ko" lang="ko">${esc(l.ko)}</div></div></div>`;
    }
  });
  $("lines").innerHTML = html;
  $("jump").innerHTML = opts;
  $("jump").onchange = e => { const v = e.target.value; if (v !== "") { $("sec" + v).scrollIntoView({ behavior: "smooth" }); e.target.value = ""; } };
  const lines = [...document.querySelectorAll(".line")];
  const T = lines.map(l => +l.dataset.t);

  // ---------- 재생 엔진 (유튜브 / MP3) ----------
  const au = $("au");
  let yt = null, ytReady = false, ytState = -1, ytPromise = null;
  const hasMp3 = !!m.audio, hasYt = !!m.youtube;
  let mode = store.get("cs_src", "yt");
  if (mode === "yt" && !hasYt) mode = "mp3";
  if (mode === "mp3" && !hasMp3) mode = "yt";

  const E = {
    time: () => mode === "yt" ? (ytReady ? yt.getCurrentTime() || 0 : 0) : au.currentTime,
    dur: () => mode === "yt" ? (ytReady ? yt.getDuration() || 0 : 0) : (au.duration || 0),
    paused: () => mode === "yt" ? !(ytState === 1 || ytState === 3) : au.paused,
    async play() {
      if (mode === "yt") { await ensureYT(); yt.playVideo(); watchIOS(); }
      else { try { await au.play(); } catch {} }
    },
    pause() { if (mode === "yt") { ytReady && yt.pauseVideo(); } else au.pause(); },
    async seek(t) {
      if (mode === "yt") { await ensureYT(); yt.seekTo(t, true); return; }
      if (au.readyState < 1) await new Promise(r => au.addEventListener("loadedmetadata", r, { once: true }));
      au.currentTime = t;
    },
    rate(r) { if (mode === "yt") { ytReady && yt.setPlaybackRate(r); } else au.playbackRate = r; },
  };

  function ensureYT() {
    if (ytPromise) return ytPromise;
    ytPromise = new Promise(res => {
      window.onYouTubeIframeAPIReady = () => {
        yt = new YT.Player("yt", {
          videoId: m.youtube, host: "https://www.youtube-nocookie.com",
          playerVars: { playsinline: 1, rel: 0, modestbranding: 1, hl: "es" },
          events: {
            onReady: () => { ytReady = true; E.rate(+$("rate").value); res(); },
            onStateChange: e => { ytState = e.data; updPlayBtn(); },
          },
        });
      };
      const s = document.createElement("script");
      s.src = "https://www.youtube.com/iframe_api";
      document.head.appendChild(s);
    });
    return ytPromise;
  }
  // 아이폰 등에서는 처음 한 번은 영상 화면을 직접 눌러야 재생되는 경우가 있어요.
  function watchIOS() {
    setTimeout(() => {
      if (mode === "yt" && ytState !== 1 && ytState !== 3) {
        $("srcHint").innerHTML = "⚠ Si no empieza, <b>toca una vez el ▶ del vídeo</b>. Después, puedes tocar las frases.";
        $("ytbox").scrollIntoView({ behavior: "smooth", block: "center" });
      }
    }, 1500);
  }

  function setMode(next, keepTime) {
    const t = keepTime ? E.time() : 0, wasPlaying = !E.paused();
    E.pause();
    mode = next; store.set("cs_src", mode);
    document.querySelectorAll("#srcSel button").forEach(b => b.setAttribute("aria-pressed", b.dataset.src === mode));
    $("ytbox").style.display = mode === "yt" ? "" : "none";
    $("srcHint").innerHTML = mode === "yt"
      ? `Vídeo oficial de YouTube (<a href="https://www.youtube.com/watch?v=${esc(m.youtube)}" target="_blank" rel="noopener">${esc(channel)}</a>). Si apagas la pantalla, puede parar.`
      : "Audio MP3. Puedes escuchar con la pantalla apagada.";
    if (mode === "mp3" && !au.src) au.src = base + m.audio;
    if (mode === "yt") ensureYT();
    if (t > 0) E.seek(t).then(() => wasPlaying && E.play());
    updPlayBtn();
  }
  document.querySelectorAll("#srcSel button").forEach(b => {
    if ((b.dataset.src === "yt" && !hasYt) || (b.dataset.src === "mp3" && !hasMp3)) b.disabled = true;
    b.onclick = () => b.dataset.src !== mode && setMode(b.dataset.src, true);
  });
  if (!(hasYt && hasMp3)) $("srcSel").style.display = "none";

  // ---------- 화면 동기화 ----------
  let cur = -1, loopIdx = -1, seeking = false;
  const idxAt = t => { let lo = 0, hi = T.length - 1, r = -1; while (lo <= hi) { const k = (lo + hi) >> 1; if (T[k] <= t + 0.05) { r = k; lo = k + 1; } else hi = k - 1; } return r; };
  const lineEnd = i => i + 1 < T.length ? T[i + 1] : (E.dur() || 1e9);
  function setActive(i) {
    if (i === cur) return;
    if (cur >= 0) lines[cur].classList.remove("active");
    cur = i;
    if (i < 0) return;
    const l = lines[i]; l.classList.add("active");
    $("now").textContent = l.querySelector(".who").firstChild.textContent + ": " + l.querySelector(".es").textContent;
    if ($("optScroll").checked && !E.paused() && $("pane-listen").classList.contains("on")) {
      const r = l.getBoundingClientRect(), barH = document.querySelector(".bar").offsetHeight;
      if (r.top < 120 || r.bottom > innerHeight - barH - 20) l.scrollIntoView({ behavior: "smooth", block: "center" });
    }
  }
  function updPlayBtn() {
    const p = E.paused();
    $("btnPlay").textContent = p ? "▶" : "❚❚";
    $("btnPlay").setAttribute("aria-label", p ? "Reproducir" : "Pausar");
  }
  setInterval(() => {
    const t = E.time(), d = E.dur();
    if (d && +$("seek").max !== d) { $("seek").max = d; $("dur").textContent = fmt(d); }
    if ($("optLoop").checked && loopIdx >= 0 && !E.paused() && t >= lineEnd(loopIdx) - 0.05) { E.seek(T[loopIdx]); return; }
    if (!seeking) $("seek").value = t;
    $("seek").style.setProperty("--p", (d ? Math.min(100, +$("seek").value / d * 100) : 0) + "%");
    $("cur").textContent = fmt(t);
    setActive(idxAt(t));
  }, 200);
  ["play", "pause", "ended"].forEach(ev => au.addEventListener(ev, updPlayBtn));
  au.addEventListener("error", () => { if (mode === "mp3") $("now").textContent = "⚠ No se puede cargar el audio. Usa YouTube, por favor."; });

  async function playLine(i) {
    i = Math.max(0, Math.min(lines.length - 1, i));
    loopIdx = i; setActive(i);
    await E.seek(T[i]); E.play();
  }
  lines.forEach((l, i) => l.addEventListener("click", () => playLine(i)));
  $("btnPlay").onclick = () => E.paused() ? E.play() : E.pause();
  $("btnPrev").onclick = () => playLine((cur < 0 ? 0 : cur) - 1);
  $("btnNext").onclick = () => playLine(cur + 1);
  $("seek").addEventListener("input", e => { seeking = true; $("cur").textContent = fmt(+e.target.value); const d = +e.target.max; e.target.style.setProperty("--p", (d ? +e.target.value / d * 100 : 0) + "%"); });
  $("seek").addEventListener("change", e => { E.seek(+e.target.value); seeking = false; loopIdx = idxAt(+e.target.value); });
  $("rate").onchange = e => E.rate(+e.target.value);
  // 글자 크기 (보통 · 크게 · 아주 크게) — 대본·단어장에 적용, 기기에 저장
  const setZoom = z => {
    document.documentElement.style.setProperty("--z", z);
    $("fseg").querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", +b.dataset.z === z));
  };
  setZoom(store.get("cs_zoom", 1));
  $("fseg").onclick = e => { const b = e.target.closest("[data-z]"); if (b) { store.set("cs_zoom", +b.dataset.z); setZoom(+b.dataset.z); } };
  $("optSt").checked = store.get("cs_stress", true);
  document.body.classList.toggle("nost", !$("optSt").checked);
  $("optSt").onchange = e => { document.body.classList.toggle("nost", !e.target.checked); store.set("cs_stress", e.target.checked); };
  $("optKo").checked = store.get("cs_ko", false);
  document.body.classList.toggle("noko", !$("optKo").checked);
  $("optKo").onchange = e => { document.body.classList.toggle("noko", !e.target.checked); store.set("cs_ko", e.target.checked); };
  $("optLoop").onchange = e => { loopIdx = e.target.checked ? Math.max(cur, 0) : -1; };
  document.addEventListener("keydown", e => {
    if (e.code === "Space" && !/INPUT|SELECT|BUTTON|TEXTAREA/.test(e.target.tagName)) { e.preventDefault(); $("btnPlay").click(); }
  });
  setMode(mode, false);

  // ---------- 교재 ----------
  let bookLoaded = false;
  async function loadBook() {
    if (bookLoaded) return; bookLoaded = true;
    $("wbtools").innerHTML = m.pdf ? `<a class="btn ghost" href="${base + m.pdf}" target="_blank" rel="noopener">📄 Abrir PDF</a>
      <a class="btn primary" href="${base + m.pdf}" download="libro_espanol_${m.date}_Ep${m.ep}.pdf">⬇ Guardar PDF</a>` : "";
    const wb = $("wb");
    if (m.workbookHtml) {
      wb.innerHTML = '<p class="hint">Cargando el libro…</p>';
      const src = await fetch(base + m.workbookHtml).then(r => r.text());
      const doc = new DOMParser().parseFromString(src, "text/html");
      const css = [...doc.querySelectorAll("style")].map(s => s.textContent).join("\n").replace(/(^|[}\s,])body\{/g, "$1.wbroot{");
      const host = document.createElement("div"); host.className = "wbhost";
      const root = host.attachShadow({ mode: "open" });
      root.innerHTML = `<style>${css}.wbroot{padding-top:4px}</style><div class="wbroot">${doc.body.innerHTML}</div>`;
      wb.replaceChildren(host);
      const p = document.createElement("p"); p.className = "hint";
      p.textContent = "Haz los ejercicios en el PDF impreso o en tu cuaderno. Las respuestas están al final del libro.";
      wb.prepend(p);
    } else if (m.pages) {
      let im = '<p class="hint">Toca una página para verla más grande.</p><div class="pages">';
      for (let i = 1; i <= m.pages; i++) {
        const f = `${base}pages/p${String(i).padStart(2, "0")}.jpg`;
        im += `<a href="${f}" target="_blank" rel="noopener"><img src="${f}" loading="lazy" alt="Libro, página ${i}"></a>`;
      }
      wb.innerHTML = im + "</div>";
    } else wb.innerHTML = '<p class="hint">El libro de esta semana llega pronto.</p>';
  }

  // ---------- 단어장 ----------
  const vkey = "cs_vocab_" + m.date + (ex ? "_" + ex.id : "");
  const known = new Set(store.get(vkey, []));
  let vh = "";
  data.vocab.forEach((g, gi) => {
    vh += `<div class="vgroup"><h3>${esc(g.title)}</h3>`;
    g.rows.forEach(([w, mean], ri) => {
      const id = gi + "-" + ri;
      vh += `<label class="vrow${known.has(id) ? " done" : ""}" data-id="${id}"><input type="checkbox"${known.has(id) ? " checked" : ""} aria-label="Aprendida">
        <span class="w">${ES.html(w)}</span><span class="m" lang="ko">${esc(mean)}</span></label>`;
    });
    vh += "</div>";
  });
  $("vlist").innerHTML = vh;
  const total = document.querySelectorAll(".vrow").length;
  const prog = () => $("vprog").textContent = `Palabras aprendidas: ${known.size} / ${total} · Se guardan solo en este dispositivo.`;
  prog();
  $("vlist").addEventListener("change", e => {
    const row = e.target.closest(".vrow"); const id = row.dataset.id;
    e.target.checked ? known.add(id) : known.delete(id);
    row.classList.toggle("done", e.target.checked);
    store.set(vkey, [...known]); prog();
  });
  $("vlist").addEventListener("click", e => {
    if (e.target.classList.contains("m") && document.body.classList.contains("hidemean")) { e.preventDefault(); e.target.closest(".vrow").classList.toggle("peek"); }
  });
  const tog = (btn, cls) => { const on = btn.getAttribute("aria-pressed") !== "true"; btn.setAttribute("aria-pressed", on); document.body.classList.toggle(cls, on); };
  $("vHide").onclick = e => { tog(e.currentTarget, "hidemean"); document.querySelectorAll(".vrow.peek").forEach(r => r.classList.remove("peek")); };
  $("vUndone").onclick = e => tog(e.currentTarget, "undone");

  showTab(location.hash.slice(1));
})();
