/* S15, chapter 5: from a slip to the simplest formula in four steps. The words are in figure.yaml. The still twin is
   figs/S15/s15-05-ratio-finder.py. */
chbFigure("ratio-finder", (function () {
  var W = 400, H = 214, MARK = "#0F6868", WARN = "#B45309", ROW = 34, TOP = 50;
  var SLIPS = [
    { en: "dish A", vi: "đĩa A", parts: [["C", 40.0, 12.01], ["H", 6.7, 1.008], ["O", 53.3, 16.00]], formula: [1, 2, 1] },
    { en: "rust", vi: "gỉ sắt", parts: [["Fe", 69.9, 55.85], ["O", 30.1, 16.00]], formula: [2, 3] },
    { en: "black iron oxide", vi: "oxide sắt đen", parts: [["Fe", 72.4, 55.85], ["O", 27.6, 16.00]], formula: [3, 4] },
    { en: "hard white powder", vi: "bột trắng cứng", parts: [["Al", 52.9, 26.98], ["O", 47.1, 16.00]], formula: [2, 3] },
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function steps(v) {                                         // moles in 100 g, the ratio, and the ratio times the chosen number
    var moles = SLIPS[v.slip - 1].parts.map(function (p) { return p[1] / p[2]; }), least = Math.min.apply(null, moles);
    return { moles: moles, ratio: moles.map(function (n) { return n / least; }), end: moles.map(function (n) { return v.times * n / least; }) };
  }
  function whole(list) { return list.every(function (x) { return Math.abs(x - Math.round(x)) < 0.05; }); }
  function formula(slip) {
    return slip.parts.map(function (p, i) { return p[0] + (slip.formula[i] > 1 ? "\u2080\u2081\u2082\u2083\u2084"[slip.formula[i]] : ""); }).join("");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = steps(v), end = s.end.map(function (x) { return Math.round(100 * x) / 100; }), say = "open", k;
      if (whole(s.end)) {
        say = "found";
        for (k = 1; k < v.times; k++) if (whole(s.ratio.map(function (x) { return k * x; }))) say = "large";
      }
      return { first: end[0], second: end[1], third: end.length > 2 ? end[2] : null, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", slip = SLIPS[v.slip - 1], s = steps(v), n = slip.parts.length, col = m.say === "open" ? WARN : MARK;
      var X = n === 3 ? [210, 285, 360] : [230, 340];
      var names = vi ? ["phiếu", "số mol trong 100 g", "chia cho số nhỏ nhất", "nhân với " + v.times] : ["the slip", "moles in 100 g", "divide by the smallest", "times " + v.times];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(rect(8, TOP + 3 * ROW, W - 16, ROW, col, 0.12));
      out.push(text("lab", 16, 28, slip[vi ? "vi" : "en"], "start", MARK));
      slip.parts.forEach(function (p, i) {
        out.push(text("lab", X[i], 28, p[0], "middle", MARK));
        [t.num(p[1], 1) + "\u00a0%", t.num(s.moles[i], n === 3 ? 2 : 3), t.num(s.ratio[i], 2), t.num(s.end[i], 2)].forEach(function (w, k) {
          out.push(text("lab", X[i], TOP + k * ROW + 22, w));
        });
      });
      names.forEach(function (w, k) { out.push(line("grid", 8, TOP + k * ROW, W - 8, TOP + k * ROW) + text("lab", 16, TOP + k * ROW + 22, w, "start")); });
      out.push(text("lab", W / 2, 206, m.say === "open" ? (vi ? "chưa có công thức" : "no formula yet") : (vi ? "công thức đơn giản nhất: " : "simplest formula: ") + formula(slip), "middle", col));
      return out.join("");
    },
  };
})());
