/* 스페인어 본문 꾸미기 (2026-12-19)
   1) 2음절 이상 단어의 강세 모음에 <b class="st"> 표시 (원래 철자는 그대로)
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
      const i = stressIndex(t);
      return i < 0 ? esc(t) : esc(t.slice(0, i)) + '<b class="st">' + esc(t[i]) + "</b>" + esc(t.slice(i + 1));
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
  return { html, stressIndex, num };
})();
