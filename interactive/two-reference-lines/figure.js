/* P3, chapter 10: chloroform in acetone at 35.17 °C. One curve, counted from Raoult's line and from Henry's line. The curve is
   the one of Zawidzki (1900). The still twin is figs/P3/p3-10-two-reference-lines.py. */
chbFigure("two-reference-lines", (function () {
  var PURE = 293.1, HENRY = 148, A2 = -2.434, A3 = 1.478;
  var W = 400, H = 250, X0 = 40, X1 = 262, Y0 = 214, Y1 = 20, PM = 300, BROWN = "#B45309", GREEN = "#3F6212";
  function f1(q) { return q.toFixed(1); }
  function px(x) { return X0 + (X1 - X0) * x; }
  function py(p) { return Y0 - (Y0 - Y1) * p / PM; }
  function press(x) { var o = 1 - x; return PURE * x * Math.exp(A2 / 2 * o * o + A3 / 3 * o * o * o); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (dash ? 'stroke-dasharray="' + dash + '" ' : "") + ink("stroke", hex) + "/>";
  }
  function dot(x, p, r, hex) { return '<circle cx="' + f1(px(x)) + '" cy="' + f1(py(p)) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = press(v.x), g = p / (PURE * v.x), h = p / (HENRY * v.x);
      return { p: p, a: p / PURE, g: g, ah: p / HENRY, gh: h, say: h < 1.1 ? "henry" : g > 0.95 ? "raoult" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", i;
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      [0, 100, 200, 300].forEach(function (p) { out.push(text("num", X0 - 6, py(p) + 4, t.num(p, 0), "end")); });
      [0, 0.5, 1].forEach(function (x) { out.push(text("num", px(x), Y0 + 16, t.num(x, x === 0.5 ? 1 : 0))); });
      out.push(text("lab", X0 + 6, 13, vi ? "áp suất, mmHg" : "pressure, mmHg", "start"));
      out.push(text("lab", px(0.5), Y0 + 32, vi ? "phần mol của chloroform" : "mole fraction of chloroform"));
      out.push(line(px(0), py(0), px(1), py(PURE), "#6B7280", 1.2, "6 4"), line(px(0), py(0), px(1), py(HENRY), GREEN, 1.4, "7 3 1.5 3"));
      for (i = 0; i <= 50; i++) d += (i ? " L" : "M") + f1(px(i / 50)) + "," + f1(py(press(i / 50)));
      out.push('<path fill="none" stroke-width="2" d="' + d + '" ' + ink("stroke", BROWN) + "/>");
      out.push(line(px(v.x), Y0, px(v.x), py(PURE * v.x), "#1a1a1a", 0.9, "2 3"));
      out.push(dot(v.x, PURE * v.x, 3, "#6B7280"), dot(v.x, HENRY * v.x, 3, GREEN), dot(v.x, m.p, 5, BROWN));
      out.push(text("lab", X1 + 10, py(PURE) + 2, vi ? "đường Raoult" : "Raoult's line", "start"));
      out.push(text("num", X1 + 10, py(PURE) + 19, "γ = " + t.num(m.g, 2), "start"));
      out.push(text("lab", X1 + 10, py(HENRY) + 2, vi ? "đường Henry" : "Henry's line", "start", GREEN));
      out.push(text("num", X1 + 10, py(HENRY) + 19, "γ = " + t.num(m.gh, 2), "start", GREEN));
      return out.join("");
    },
  };
})());
