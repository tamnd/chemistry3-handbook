/* P3, chapter 10: pressure over mixtures of two liquids, for a coefficient that the reader chooses. Both coefficients are equal
   at half and half, and ln γ grows with the square of the share of strangers. The still twin has three measured mixtures:
   figs/P3/p3-10-raoult-and-real.py. */
chbFigure("raoult-and-real", (function () {
  var PA = 300, PB = 350, W = 400, H = 262, X0 = 42, X1 = 282, Y0 = 226, Y1 = 22, PM = 600;
  var BROWN = "#B45309", BLUE = "#2F6690", INK = "#1a1a1a", GREY = "#6B7280";
  function f1(q) { return q.toFixed(1); }
  function px(x) { return X0 + (X1 - X0) * x; }
  function py(p) { return Y0 - (Y0 - Y1) * p / PM; }
  function first(x, g) { return PA * x * Math.exp(4 * Math.log(g) * (1 - x) * (1 - x)); }
  function second(x, g) { return PB * (1 - x) * Math.exp(4 * Math.log(g) * x * x); }
  function total(x, g) { return first(x, g) + second(x, g); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function curve(fn, g, hex) {
    var d = "", i;
    for (i = 0; i <= 60; i++) d += (i ? " L" : "M") + f1(px(i / 60)) + "," + f1(py(fn(i / 60, g)));
    return '<path fill="none" stroke-width="2" d="' + d + '" ' + ink("stroke", hex) + "/>";
  }
  function straight(p, q) {
    return '<line stroke-width="1.1" stroke-dasharray="5 4" x1="' + px(0) + '" y1="' + f1(py(p)) + '" x2="' + px(1) + '" y2="' + f1(py(q)) + '" ' + ink("stroke", GREY) + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { real: total(0.5, v.g), line: (PA + PB) / 2, rare: Math.pow(v.g, 4), say: v.g < 0.995 ? "low" : v.g > 1.005 ? "high" : "equal" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 200, 400, 600].forEach(function (p) { out.push(text("num", X0 - 6, py(p) + 4, t.num(p, 0), "end")); });
      [0, 0.5, 1].forEach(function (x) { out.push(text("num", px(x), Y0 + 16, t.num(x, x === 0.5 ? 1 : 0))); });
      out.push(text("lab", X0 + 6, 14, vi ? "áp suất, mmHg" : "pressure, mmHg", "start"));
      out.push(text("lab", px(0.5), Y0 + 32, vi ? "phần mol của A" : "mole fraction of A"));
      out.push(straight(0, PA), straight(PB, 0), straight(PB, PA));
      out.push(curve(first, v.g, BROWN), curve(second, v.g, BLUE), curve(total, v.g, INK));
      out.push(text("lab", X1 + 12, 60, vi ? "tổng" : "total", "start", INK));
      out.push(text("lab", X1 + 12, 82, vi ? "phần của A" : "part of A", "start", BROWN));
      out.push(text("lab", X1 + 12, 104, vi ? "phần của B" : "part of B", "start", BLUE));
      out.push(text("lab", X1 + 12, 126, vi ? "nét đứt: Raoult" : "dashed: Raoult", "start", GREY));
      return out.join("");
    },
  };
})());
