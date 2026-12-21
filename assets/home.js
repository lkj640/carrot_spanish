(async () => {
  const { esc, cap, todayKST, fmtDate, daysBetween, isUpcoming, load } = CS;
  const app = document.getElementById("app");
  let data;
  try { data = await load(); } catch (e) { app.innerHTML = '<p class="hint">No se puede cargar la información. Actualiza la página, por favor.</p>'; return; }
  const plan = await fetch("plan.json", { cache: "no-cache" }).then(r => r.json()).catch(() => null);
  // 학습 순서: 1주차 = plan.start, 매주 일요일 (주차에 "date"가 있으면 그 날짜)
  const addDays = (d, n) => new Date(Date.parse(d) + n * 864e5).toISOString().slice(0, 10);
  const weeks = plan ? plan.stages.flatMap((st, si) => st.weeks.map(w => ({ ...w, si, date: w.date || addDays(plan.start, 7 * (w.week - 1)) }))) : [];
  const D = data.defaults, today = todayKST();
  document.getElementById("tagline").textContent = `${D.day} ${D.time} · ${D.place}`;

  const list = data.meetings;
  const next = list.find(m => isUpcoming(m.date, today));
  const link = m => `meeting.html?d=${m.date}`;
  let html = "";

  if (next) {
    const n = daysBetween(today, next.date);
    const dday = n === 0 ? esc(next.time || D.time) : `D-${n}`;
    html += `<section class="card notice">
      <div class="top"><span class="chip red">📢 ${n === 0 ? "La reunión de hoy" : "Próxima reunión"}</span><span class="dday">${dday}</span></div>
      <div class="chip yel">Ep.${esc(next.ep)} · ${esc(next.level || "A1")}</div>
      <h2>${esc(next.emoji || "")} ${esc(next.title)}</h2>
      <div class="es">${esc(next.es || "")}</div>
      <dl class="info">
        <dt>📅 Fecha</dt><dd>${cap(fmtDate(next.date))}, ${esc(next.time || D.time)}</dd>
        <dt>📍 Lugar</dt><dd><a href="${esc(next.mapUrl || D.mapUrl)}" target="_blank" rel="noopener">${esc(next.place || D.place)}</a></dd>
        <dt>🎒 Qué traer</dt><dd>${esc(next.bring || D.bring)}</dd>
      </dl>
      ${next.notice ? `<div class="msg">${esc(next.notice)}</div>` : ""}
      ${next.topics ? `<b style="font-size:14px">Esta semana aprendemos</b><ul class="topics">${next.topics.map(t => `<li>${esc(t)}</li>`).join("")}</ul>` : ""}
      ${next.extras && next.extras.length ? `<b style="font-size:14px;display:block;margin-top:14px">Más materiales</b><div class="extras">${next.extras.map((e, i) => `<a href="${link(next)}&x=${encodeURIComponent(e.id)}">
          <span class="em">${esc(e.emoji || "📎")}</span><span><span class="d">Material ${i + 2}${e.channel ? " · " + esc(e.channel) : ""}${e.duration ? " · " + esc(e.duration) : ""}</span><br>
          <span class="t">${esc(e.title)}</span><br><span class="d">${esc(e.es || "")}</span></span></a>`).join("")}</div>` : ""}
      <div class="btns">
        <a class="btn primary" href="${link(next)}#listen">🎧 Escuchar</a>
        <a class="btn ghost" href="${link(next)}#book">📘 Ver el libro</a>
      </div>
    </section>`;
  } else {
    const pw = weeks.find(w => isUpcoming(w.date, today));
    html += `<section class="card notice"><div class="top"><span class="chip red">📢 Próxima reunión</span>${pw ? `<span class="dday">D-${daysBetween(today, pw.date)}</span>` : ""}</div>
      ${pw ? `<div class="chip yel">Semana ${pw.week} · Ep.${pw.ep} · A1</div><h2>${esc(pw.emoji)} ${esc(pw.title)}</h2>
        <div class="msg">Este es el tema del ${fmtDate(pw.date)}. Los materiales llegan pronto. Mientras tanto, puedes escuchar <a href="https://www.youtube.com/watch?v=${esc(pw.youtube)}" target="_blank" rel="noopener">el vídeo de YouTube</a>.</div>`
      : `<h2>Pronto anunciamos la próxima reunión</h2>`}
      <dl class="info"><dt>📅 Fecha</dt><dd>${pw ? cap(fmtDate(pw.date)) : esc(D.day)}, ${esc(D.time)}</dd>
      <dt>📍 Lugar</dt><dd><a href="${esc(D.mapUrl)}" target="_blank" rel="noopener">${esc(D.place)}</a></dd>
      <dt>🎒 Qué traer</dt><dd>${esc(D.bring)}</dd></dl></section>`;
  }

  html += "<!--plan-->";

  const item = (m, chip) => `<a class="mitem" href="${link(m)}">
      <div class="em">${esc(m.emoji || "📗")}</div>
      <div><div class="d">${cap(fmtDate(m.date))} · Ep.${esc(m.ep)} ${chip}</div>
      <div class="t">${esc(m.title)}</div><div class="d">${esc(m.es || "")}${m.extras && m.extras.length ? ` · 📎 +${m.extras.length} material${m.extras.length > 1 ? "es" : ""}` : ""}</div></div>
      <div class="go">›</div></a>`;
  const upcoming = list.filter(m => isUpcoming(m.date, today) && m !== next);
  const past = list.filter(m => !isUpcoming(m.date, today)).reverse();
  if (upcoming.length) html += `<h3 class="sec">Próximas reuniones</h3><div class="mlist">${upcoming.map(m => item(m, '<span class="chip">Pronto</span>')).join("")}</div>`;
  if (next) html += `<h3 class="sec">${past.length ? "Todas las reuniones" : "Reuniones"}</h3><div class="mlist">${item(next, `<span class="chip red">${next.date === today ? "Hoy" : "Próxima"}</span>`)}${past.map(m => item(m, '<span class="chip gray">Anterior</span>')).join("")}</div>`;
  else html += `<h3 class="sec">Reuniones anteriores</h3><div class="mlist">${past.map(m => item(m, '<span class="chip gray">Anterior</span>')).join("")}</div>`;

  // ---------- A1 학습 순서 (공지 카드 바로 아래) ----------
  let planHtml = "";
  if (weeks.length) {
    const done = weeks.filter(w => !isUpcoming(w.date, today)).length;
    const curW = weeks[done];
    const mByDate = Object.fromEntries(list.map(m => [m.date, m]));
    planHtml = `<h3 class="sec">📚 ${esc(plan.title)} · ${weeks.length} semanas</h3>
    <section class="card plan">
      <p class="pnote">${esc(plan.note)}</p>
      <div class="pbar" role="progressbar" aria-valuemin="0" aria-valuemax="${weeks.length}" aria-valuenow="${done}"><i style="width:${(done / weeks.length * 100).toFixed(1)}%"></i></div>
      <div class="pstat">${done} / ${weeks.length} semanas completadas${curW ? ` · Ahora: <b>semana ${curW.week}, ${esc(curW.title)}</b>` : " · 🎉 ¡A1 completo!"}</div>
      ${plan.stages.map((st, si) => {
        const ws = weeks.filter(w => w.si === si);
        const open = curW ? curW.si === si : si === plan.stages.length - 1;
        const nDone = ws.filter(w => !isUpcoming(w.date, today)).length;
        return `<details class="stage"${open ? " open" : ""}><summary><span>${esc(st.title)}</span><span class="sc">${nDone === ws.length ? "✅" : `${nDone}/${ws.length}`}</span></summary>
          ${ws.map(w => {
            const st2 = w === curW ? "cur" : isUpcoming(w.date, today) ? "" : "done";
            const m = mByDate[w.date];
            const href = m ? `meeting.html?d=${w.date}` : `https://www.youtube.com/watch?v=${esc(w.youtube)}`;
            return `<a class="wk ${st2}" href="${href}"${m ? "" : ' target="_blank" rel="noopener"'}>
              <span class="n">Sem. ${w.week}</span><span class="em">${esc(w.emoji)}</span>
              <span class="b"><span class="t">${esc(w.title)}</span><span class="d">${cap(fmtDate(w.date))} · Ep.${w.ep}${m ? " · 📘 Materiales" : " · ▶ YouTube"}${w.tip ? " · " + esc(w.tip) : ""}</span></span>
              <span class="st">${st2 === "done" ? "✓" : st2 === "cur" ? "Ahora" : ""}</span></a>`;
          }).join("")}</details>`;
      }).join("")}
      <a class="btn ghost plist" href="${esc(plan.playlist)}" target="_blank" rel="noopener">▶ Ver toda la lista en YouTube</a>
    </section>`;
  }

  app.innerHTML = html.replace("<!--plan-->", planHtml);
  document.getElementById("foot").innerHTML =
    `Fuente del pódcast: <a href="${esc(data.site.sourceUrl)}" target="_blank" rel="noopener">${esc(data.site.source)}</a><br>
     Las traducciones y los libros son materiales de estudio de nuestro grupo.`;
})();
