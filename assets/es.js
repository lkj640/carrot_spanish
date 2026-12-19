/* 스페인어 본문 꾸미기 (2026-12-19)
   1) 2음절 이상 단어의 강세 음절에 <b class="st"> 표시 (원래 철자는 그대로)
   2) 숫자 옆에 스페인어 읽기: 20 → 20(veinte)                                  */
window.ES = (() => {
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const VOW = "aeiouáéíóúü", ACC = "áéíóú", STRONG = "aeoáéóíú"; // 강세 있는 í ú 는 이중모음을 끊어요
  const SKIP = new Set(["easy", "spanish", "podcast", "ok", "okay"]);

  // 단어 안에서 강세 모음의 위치(글자 index)를 돌려줘요. 1음절이면 -1.
  function stressIndex(word) {
    const w = word.toLowerCase();
    if (SKIP.has(w) || (word.length > 1 && word === word.toUpperCase())) return -1;
    const v = []; // 모음 위치
    for (let i = 0; i < w.length; i++) {
      const c = w[i];
      if (c === "u" && i > 0 && (w[i - 1] === "q" || (w[i - 1] === "g" && "eiéí".includes(w[i + 1] || "")))) continue; // que, qui, gue, gui
      if (VOW.includes(c) || (c === "y" && i === w.length - 1 && i > 0 && VOW.includes(w[i - 1]))) v.push(i);
    }
    const nuc = []; // 음절 핵 = 모음 묶음
    for (const i of v) {
      const last = nuc[nuc.length - 1];
      const p = last && last[last.length - 1];
      const strong = c => STRONG.includes(w[c]);
      if (last && p === i - 1 && !(strong(p) && strong(i))) last.push(i); else nuc.push([i]);
    }
    if (nuc.length < 2) return -1;
    for (const n of nuc) for (const i of n) if (ACC.includes(w[i])) return i; // 쓰인 강세 부호
    const end = w[w.length - 1];
    const n = "aeiouns".includes(end) ? nuc[nuc.length - 2] : nuc[nuc.length - 1];
    const s = n.find(i => "aeo".includes(w[i]));
    return s !== undefined ? s : n[n.length - 1];
  }

  // 강세 음절의 [시작, 끝) 글자 범위. 1음절이면 null.
  // 음절 나누기: 모음 사이 자음 1개 → 뒤 음절, 2개 → 나눔 (pl·br·tr 같은 짝과 ch·ll·rr·qu는 안 나눔)
  const PAIR = new Set(["pl", "bl", "fl", "cl", "gl", "kl", "pr", "br", "fr", "cr", "gr", "kr", "tr", "dr"]);
  function stressSyllable(word) {
    const si = stressIndex(word);
    if (si < 0) return null;
    const w = word.toLowerCase();
    const isV = i => {
      const c = w[i];
      if (c === "u" && i > 0 && (w[i - 1] === "q" || (w[i - 1] === "g" && "eiéí".includes(w[i + 1] || "")))) return false;
      return VOW.includes(c) || (c === "y" && i === w.length - 1 && i > 0 && VOW.includes(w[i - 1]));
    };
    // 모음 묶음(음절 핵) 찾기 — stressIndex와 같은 규칙
    const nuc = [];
    for (let i = 0; i < w.length; i++) if (isV(i)) {
      const last = nuc[nuc.length - 1], p = last && last[1] - 1;
      if (last && p === i - 1 && !(STRONG.includes(w[p]) && STRONG.includes(w[i]))) last[1] = i + 1; else nuc.push([i, i + 1]);
    }
    // 핵 사이 자음을 단위(ch·ll·rr·qu·gu는 한 단위)로 나눠 경계 정하기
    const starts = [0];
    for (let k = 0; k < nuc.length - 1; k++) {
      const a = nuc[k][1], b = nuc[k + 1][0];
      const units = [];
      for (let i = a; i < b;) {
        const two = w.slice(i, i + 2);
        if (["ch", "ll", "rr", "qu", "gu"].includes(two) && i + 2 <= b) { units.push([i, two]); i += 2; } else { units.push([i, w[i]]); i++; }
      }
      let cut;
      if (units.length === 0) cut = b;
      else if (units.length === 1) cut = units[0][0];
      else {
        const lastTwo = units.slice(-2).map(u => u[1]).join("");
        cut = PAIR.has(lastTwo) ? units[units.length - 2][0] : units[units.length - 1][0];
      }
      starts.push(cut);
    }
    starts.push(w.length);
    for (let k = 0; k < nuc.length; k++) if (si >= nuc[k][0] && si < nuc[k][1]) return [starts[k], starts[k + 1]];
    return null;
  }

  const U = ["cero", "uno", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once", "doce", "trece", "catorce", "quince", "dieciséis", "diecisiete", "dieciocho", "diecinueve", "veinte", "veintiuno", "veintidós", "veintitrés", "veinticuatro", "veinticinco", "veintiséis", "veintisiete", "veintiocho", "veintinueve"];
  const T = ["", "", "", "treinta", "cuarenta", "cincuenta", "sesenta", "setenta", "ochenta", "noventa"];
  const H = ["", "ciento", "doscientos", "trescientos", "cuatrocientos", "quinientos", "seiscientos", "setecientos", "ochocientos", "novecientos"];
  function num(n) {
    if (n < 30) return U[n];
    if (n < 100) return T[Math.floor(n / 10)] + (n % 10 ? " y " + U[n % 10] : "");
    if (n === 100) return "cien";
    if (n < 1000) return H[Math.floor(n / 100)] + (n % 100 ? " " + num(n % 100) : "");
    if (n < 1e6) { const k = Math.floor(n / 1000); return (k === 1 ? "mil" : num(k).replace(/uno$/, "ún").replace(/^ún$/, "un") + " mil") + (n % 1000 ? " " + num(n % 1000) : ""); }
    return "";
  }

  function words(text, stress) {
    return text.replace(/[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+|[^A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+/g, t => {
      if (!stress || !/^[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]/.test(t)) return esc(t);
      const r = stressSyllable(t);
      return !r ? esc(t) : esc(t.slice(0, r[0])) + '<b class="st">' + esc(t.slice(r[0], r[1])) + "</b>" + esc(t.slice(r[1]));
    });
  }

  // 본문 한 줄을 HTML로: 숫자 읽기 + 강세 표시
  function html(text, stress = true) {
    return String(text).split(/(\d+(?:[.,]\d+)?)/).map((part, k) => {
      if (k % 2 === 0) return words(part, stress);
      if (!/^\d+$/.test(part) || part.length > 6) return esc(part);
      const r = num(+part);
      return r ? esc(part) + '<span class="nw">(' + words(r, stress) + ")</span>" : esc(part);
    }).join("");
  }
  return { html, stressIndex, stressSyllable, num };
})();
