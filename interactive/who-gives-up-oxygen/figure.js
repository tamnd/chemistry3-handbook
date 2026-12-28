/* E4, chapter 2: one oxide of the ladder beside metallic iron; see figure.yaml. */
chbFigure("who-gives-up-oxygen", (function () {
  var W = 460, H = 270, ROCK = "#3F7D4E", IRON = "#6D4AA8", BAD = "#BE123C", FE = -244.9;
  // formula, energy in kJ for 1 mol of oxygen atoms (of the whole formula, divided by its oxygen atoms), English name, Vietnamese name
  var E = [["CaO", -603.1, "calcium", "calcium"], ["MgO", -569.3, "magnesium", "magnesium"], ["Al<sub>2</sub>O<sub>3</sub>", -1582.3 / 3, "aluminium", "nhôm"],
    ["UO<sub>2</sub>", -515.85, "uranium", "uranium"], ["TiO<sub>2</sub>", -444.4, "titanium", "titanium"], ["SiO<sub>2</sub>", -428.15, "silicon", "silicon"],
    ["Na<sub>2</sub>O", -376.0, "sodium", "sodium"], ["MnO", -362.9, "manganese", "manganese"], ["Cr<sub>2</sub>O<sub>3</sub>", -1053.1 / 3, "chromium", "chromium"],
    ["K<sub>2</sub>O", -322.1, "potassium", "potassium"], ["ZnO", -320.4, "zinc", "kẽm"], ["FeO", FE, "iron", "sắt"], ["CoO", -214.1, "cobalt", "cobalt"],
    ["NiO", -211.1, "nickel", "nickel"], ["PbO", -188.9, "lead", "chì"], ["Cu<sub>2</sub>O", -147.8, "copper", "đồng"], ["HgO", -58.5, "mercury", "thuỷ ngân"]];
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" style="fill:' + hex + ";fill-opacity:" + full + ";stroke:" + ink(hex) + ';stroke-width:1.5"/>'; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function sub(s) { return s.replace(/<sub>(\d)<\/sub>([A-Z]?)/g, '<tspan dy="3" font-size="75%">$1</tspan><tspan dy="-3">$2</tspan>'); }
  function py(e) { return 22 - 0.36 * e; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { energy: E[v.metal][1], change: FE - E[v.metal][1], say: v.metal < 11 ? "keeps" : v.metal === 11 ? "iron" : "gives" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', e = E[v.metal], k, y = py(e[1]);
      var hex = ROCK, name = vi ? e[3] : e[2], x, c;
      // left: the ladder
      for (k = 0; k >= -600; k -= 200) out += text("num", 34, py(k) + 4, k === 0 ? "0" : "−" + (-k), "end") + line(38, py(k), 44, py(k), "var(--ink, #1a1a1a)", 1);
      out += line(44, 18, 44, 250, "var(--ink, #1a1a1a)", 1) + line(66, 18, 66, 250, "var(--ink, #1a1a1a)", 3) + line(136, 18, 136, 250, "var(--ink, #1a1a1a)", 3);
      E.forEach(function (r, i) { out += line(66, py(r[1]), 136, py(r[1]), ink(i < 11 ? ROCK : IRON), i === 11 ? 4 : 2); });
      out += text("lab", 150, py(FE) + 4 + (v.metal === 12 || v.metal === 13 ? 10 : 0), vi ? "sắt" : "iron", "start");
      out += '<rect x="59" y="' + (y - 5).toFixed(1) + '" width="84" height="10" style="fill:none;stroke:' + ink(BAD) + ';stroke-width:2"/>';
      if (v.metal !== 11) out += text("lab", 150, y + 4 - (v.metal === 12 || v.metal === 13 ? 3 : 0), sub(e[0]), "start");
      out += text("lab", 6, 264, vi ? "kJ cho 1 mol nguyên tử O" : "kJ for 1 mol of O atoms", "start");
      // right: the oxide and the iron, before and after
      function pair(top, a, ahex, b, bhex) { return box(222, top, 100, 40, ahex, 0.22) + text("lab", 272, top + 25, a) + box(346, top, 100, 40, bhex, 0.22) + text("lab", 396, top + 25, b); }
      out += text("lab", 334, 40, vi ? "đặt cạnh nhau" : "side by side") + pair(50, sub(e[0]), hex, vi ? "sắt kim loại" : "iron, a metal", IRON);
      out += line(334, 104, 334, 142, ink(m.change < 0 ? IRON : BAD), 2.4) + '<path d="M327 134L334 144L341 134" style="fill:none;stroke:' + ink(m.change < 0 ? IRON : BAD) + ';stroke-width:2.4"/>';
      if (m.change >= 0) for (k = -1; k <= 1; k += 2) out += line(324, 122 - 9 * k, 344, 122 + 9 * k, ink(BAD), 2.6);
      c = Math.abs(m.change).toFixed(0);
      out += text("num", 356, 126, (c === "0" ? "0" : (m.change < 0 ? "−" : "+") + c) + " kJ", "start");
      if (m.change < 0) out += text("lab", 334, 168, vi ? "sắt lấy oxygen" : "iron takes the oxygen") + pair(178, name + (vi ? "" : ", free"), IRON, "FeO", ROCK);
      else out += text("lab", 334, 168, vi ? "không có gì đổi" : "nothing changes") + pair(178, sub(e[0]), hex, vi ? "sắt kim loại" : "iron, a metal", IRON);
      return out + text("lab", 334, 246, name);
    }
  };
})());
