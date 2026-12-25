/* P7, chapter 12: the seven borders of the map of iron at 25 °C and 1e-6 mol/L, one after the other. Each border ends where a third form takes over.
   Numbers from the tables NBS 270, as in figs/P7/_p7_12.py. The still twin is figs/P7/p7-12-close-the-fields.py. */
chbFigure("close-the-fields", (function () {
  var S = 0.05916, FE = -0.5863, ION = 0.769, UP = 1.373, HEM2 = 1.0126, HEMMAG = 0.2137, MAGFE = -0.0866;
  var W = 400, H = 262, X0 = 46, X1 = 384, Y0 = 220, Y1 = 28, V0 = -1, V1 = 1.4, TEAL = "#0F766E", INK = "#1a1a1a";
  var P1 = (MAGFE - FE) / S, P2 = (HEM2 - HEMMAG) / S / 2, E2 = HEMMAG - S * P2, CORNER = (HEM2 - FE) / S / 3;
  var FORMS = [["Fe", 3, -0.8, 1], ["Fe²⁺", 3.2, 0, 1], ["Fe³⁺", 0.68, 1.05, 2], ["Fe₂O₃", 9, 0.6, 3], ["Fe₃O₄", 11.9, -0.64, 5]];
  function f1(q) { return q.toFixed(1); }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(p, q, hex, width, dash) {
    return '<line stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' x1="' + f1(p[0]) + '" y1="' + f1(p[1]) + '" x2="' + f1(q[0]) +
      '" y2="' + f1(q[1]) + '" ' + ink("stroke", hex) + "/>";
  }
  function at(x, e) { return [X0 + (X1 - X0) * x / 14, Y0 - (Y0 - Y1) * (e - V0) / (V1 - V0)]; }
  function borders(n) {
    var end = n < 4 ? 14 : n < 5 ? CORNER : P1;
    return [[[0, FE], [end, FE]], [[0, ION], [n < 3 ? 14 : UP, ION]], [[UP, ION], [UP, V1]], [[UP, ION], n < 5 ? [CORNER, FE] : [P2, E2]],
      [[P2, E2], [P1, FE]], [[P1, FE], [14, MAGFE - 14 * S]], [[P2, E2], [14, HEMMAG - 14 * S]]].slice(0, n);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { n: v.n, forms: v.n < 3 ? v.n + 1 : v.n < 5 ? 4 : 5, say: "line" + v.n }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [-1, -0.5, 0, 0.5, 1].forEach(function (e) { out.push(text("num", X0 - 6, at(0, e)[1] + 4, t.num(e, e % 1 ? 1 : 0), "end")); });
      [0, 2, 4, 6, 8, 10, 12, 14].forEach(function (x) { out.push(text("num", at(x, 0)[0], Y0 + 16, t.num(x, 0))); });
      out.push(text("lab", X0 - 4, 14, vi ? "thế so với SHE, V" : "potential against SHE, V", "start"), text("lab", (X0 + X1) / 2, Y0 + 32, "pH"));
      borders(v.n).forEach(function (b, k) {
        var last = k === v.n - 1;
        out.push(line(at(b[0][0], b[0][1]), at(b[1][0], b[1][1]), last ? TEAL : INK, last ? 3.4 : 1.8));
      });
      FORMS.forEach(function (f) { if (v.n >= f[3]) { var p = at(f[1], f[2]); out.push(text("lab", p[0], p[1] + 4, f[0])); } });
      return out.join("");
    },
  };
})());
