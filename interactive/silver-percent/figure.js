/* T4, chapter 10: what one tonne of ethylene oxide costs in ethene and gives in carbon dioxide, against the share of the ethene that ends as the oxide.
   Molar masses in g/mol, heats of reaction at 25 degrees Celsius in kJ/mol. */
chbFigure("silver-percent", (function () {
  var W = 440, H = 300, LEFT = 46, TOP = 38, WIDE = 370, HIGH = 206, ETHENE = 28.054, OXIDE = 44.053, ASH = 44.009, Q1 = 105.11, Q2 = 1323.2;
  function ethene(s) { return ETHENE / OXIDE / s; }
  function ash(s) { return 2 * ASH / OXIDE * (1 / s - 1); }
  function heat(s) { return (Q1 + Q2 * (1 / s - 1)) / OXIDE; }
  function across(p) { return LEFT + WIDE * (p - 50) / 50; }
  function up(y) { return TOP + HIGH * (1 - y / 2); }
  function line(kind, a, b, c, d) { return '<line class="' + kind + '" x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '"/>'; }
  function text(kind, x, y, s, side) { return '<text class="' + kind + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.s / 100;
      return { ethene: ethene(s), ash: ash(s), heat: heat(s), say: v.s >= 100 ? "limit" : ash(s) >= 1 ? "heavy" : "light" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, base = TOP + HIGH;
      for (k = 0; k <= 5; k++) { out.push(line("grid", across(50 + 10 * k), TOP, across(50 + 10 * k), base), text("num", across(50 + 10 * k), base + 16, t.num(50 + 10 * k, 0))); }
      for (k = 0; k <= 4; k++) { out.push(line("grid", LEFT, up(k / 2), LEFT + WIDE, up(k / 2)), text("num", LEFT - 6, up(k / 2) + 4, t.num(k / 2, 1), "end")); }
      out.push(line("axis", LEFT, TOP, LEFT, base), line("axis", LEFT, base, LEFT + WIDE, base));
      [["path", ethene], ["alt", ash]].forEach(function (c) {
        var d = [];
        for (k = 0; k <= 50; k++) { d.push(across(50 + k).toFixed(1) + " " + up(c[1]((50 + k) / 100)).toFixed(1)); }
        out.push('<path class="' + c[0] + '" fill="none" d="M' + d.join("L") + '"/>');
      });
      out.push(line("ref", across(v.s), TOP, across(v.s), base));
      [m.ethene, m.ash].forEach(function (y) { out.push('<circle class="dot" r="4.5" cx="' + across(v.s).toFixed(1) + '" cy="' + up(y).toFixed(1) + '"/>'); });
      out.push(text("lab", across(51), up(0.82), vi ? "ethene đi vào" : "ethene that goes in", "start"));
      out.push(text("lab", across(60), up(1.45), vi ? "CO₂ sinh ra" : "CO₂ that forms", "start"));
      out.push(text("lab", 12, 20, vi ? "tấn cho mỗi tấn ethylene oxide" : "tonnes for each tonne of ethylene oxide", "start"));
      out.push(text("lab", LEFT + WIDE / 2, base + 38, vi ? "phần ethene trở thành ethylene oxide, %" : "share of the ethene that becomes the oxide, %"));
      return out.join("");
    }
  };
})());
