/* I1, chapter 13: from the lower chloride to the higher one, as two steps. Heats in kJ/mol. See figure.yaml. */
chbFigure("choose-the-metal", (function () {
  var W = 440, H = 300, UP = "#1D4ED8", DOWN = "#B45309", MARK = "#0F6868", ZERO = 98, K = 0.2, COST = 2 * 121.679088;
  var METAL = [["SiCl₂", "SiCl₄", -165.64456, -687.0128], ["SnCl₂", "SnCl₄", -325.0968, -511.2848], ["PbCl₂", "PbCl₄", -359.4056, -329.2808],
    ["InCl", "InCl₃", -186.188, -537.2256], ["TlCl", "TlCl₃", -204.13736, -315.0552]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls, hex) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "middle") + '" x="' + x + '" y="' + y.toFixed(1) + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>"; }
  function level(x0, x1, y, hex) { return '<line x1="' + x0 + '" y1="' + y.toFixed(1) + '" x2="' + x1 + '" y2="' + y.toFixed(1) + '" style="stroke-width:4;' + (hex ? ink("stroke", hex) : "stroke:var(--ink, #1a1a1a)") + '"/>'; }
  function arrow(x, y0, y1, hex) {
    var d = y1 > y0 ? -1 : 1, end = y1 + 2 * d;
    return '<line x1="' + x + '" y1="' + y0.toFixed(1) + '" x2="' + x + '" y2="' + (end + 9 * d).toFixed(1) + '" style="stroke-width:3;' + ink("stroke", hex) + '"/><polygon points="' + x + "," + end.toFixed(1) + " " + (x - 6) + "," + (end + 12 * d).toFixed(1) + " " + (x + 6) + "," + (end + 12 * d).toFixed(1) + '" style="stroke:none;' + ink("fill", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = METAL[v.metal], pay = (a[2] + COST - a[3]) * v.bonds / 100;
      return { cost: COST, pay: pay, left: pay - COST, say: pay > COST ? "stays" : "breaks" };
    },
    draw: function (v, m, t) {
      var a = METAL[v.metal], top = ZERO - K * m.cost, low = top + K * m.pay, good = m.left > 0;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        '<line class="ref" x1="16" y1="' + ZERO + '" x2="' + (W - 12) + '" y2="' + ZERO + '"/>' +
        level(16, 126, ZERO) + word(71, ZERO + 22, a[0] + " + Cl₂") +
        level(158, 268, top) + word(213, top - 10, a[0] + " + 2 Cl") +
        level(306, 424, low, good ? MARK : DOWN) + word(365, low + (good ? 22 : -10), a[1]) +
        arrow(172, ZERO, top, UP) + word(182, (ZERO + top) / 2 + 5, t.num(m.cost, 0), "start", "num", UP) +
        '<line class="ref" x1="268" y1="' + top.toFixed(1) + '" x2="300" y2="' + top.toFixed(1) + '"/>' +
        arrow(290, top, low, DOWN) + word(280, Math.max((top + low) / 2, ZERO + 18), t.num(m.pay, 0), "end", "num", DOWN) +
        '<line class="ref" x1="284" y1="' + low.toFixed(1) + '" x2="306" y2="' + low.toFixed(1) + '"/>';
    }
  };
})());
