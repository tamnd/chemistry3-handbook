/* S13, chapter 4: you mix three isotopes of magnesium until the mean is the number on the wall. See figure.yaml. The colours are
   those of the chapter (figs/S13/_s13_04.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("mix-to-match", (function () {
  var W = 400, H = 236, M = [23.98504, 24.98584, 25.98259], INK = ["#0F6868", "#1D4ED8", "#B45309"], MEAN = "#7E22CE";
  var WALL = 24.305, LOW = 23.6, HIGH = 26.4, X0 = 34, X1 = 392, FOOT = 178, TOP = 26;

  function X(m) { return X0 + (X1 - X0) * (m - LOW) / (HIGH - LOW); }
  function Y(s) { return FOOT - (FOOT - TOP) * s / 100; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function flag(x, hex, dash) {
    return '<line x1="' + x.toFixed(2) + '" y1="' + (FOOT + 22) + '" x2="' + x.toFixed(2) + '" y2="' + FOOT + '" style="stroke-width:2.4;' + ink("stroke", hex) + (dash ? ";stroke-dasharray:3 3" : "") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 100 - v.b - v.c, mean = (a * M[0] + v.b * M[1] + v.c * M[2]) / 100, off = mean - WALL;
      return { a: a, mean: mean, say: Math.abs(off) < 0.0015 ? (v.b === 10 ? "nature" : "match") : off > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var out = [], shares = [m.a, v.b, v.c];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line x1="' + X0 + '" y1="' + FOOT + '" x2="' + X1 + '" y2="' + FOOT + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>');
      shares.forEach(function (s, k) {
        out.push('<rect x="' + (X(M[k]) - 15).toFixed(2) + '" y="' + Y(s).toFixed(2) + '" width="30" height="' + (FOOT - Y(s)).toFixed(2) + '" style="fill-opacity:0.55;' + ink("fill", INK[k]) + ";" + ink("stroke", INK[k]) + '"/>');
        out.push(text("lab", X(M[k]), Y(s) - 6, t.num(s, 0) + " %"));
      });
      out.push(flag(X(m.mean), MEAN, false));
      out.push(text("lab", X(m.mean), FOOT + 38, t.num(m.mean, 3) + " u"));
      [24, 25, 26].forEach(function (n) { if (Math.abs(X(n) - X(m.mean)) > 34) out.push(text("num", X(n), FOOT + 16, String(n))); });
      return out.join("");
    },
  };
})());
