/* P6, chapter 2: a hundred molecules on a ladder with equal steps and a hundred on the levels 0, 1 and 3, by the Boltzmann factor;
   see figure.yaml. The shares are rounded to whole molecules so that their sum stays 100. No random number is used. */
chbFigure("temperature-slider", (function () {
  var W = 400, H = 236, FOOT = 196, STEP = 25, DISC = "#1D4ED8";
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function shares(energies, kt) {
    var w = energies.map(function (e) { return Math.exp(-e / kt); }), s = 0;
    w.forEach(function (a) { s += a; });
    return w.map(function (a) { return a / s; });
  }
  function whole(p) {
    var n = p.map(function (a) { return Math.floor(100 * a); }), rest = 100, order = p.map(function (a, i) { return i; });
    n.forEach(function (a) { rest -= a; });
    order.sort(function (i, j) { return (100 * p[j] - n[j]) - (100 * p[i] - n[i]) || i - j; });
    for (var i = 0; i < rest; i++) n[order[i]]++;
    return n;
  }
  var MANY = [], j;
  for (j = 0; j < 80; j++) MANY.push(j);
  function side(out, x0, x1, energies, n) {
    var d = 8, most = 20;
    energies.forEach(function (e, i) {
      var y = FOOT - STEP * e, k, here, row;
      out.push('<line class="axis" x1="' + x0 + '" y1="' + y + '" x2="' + x1 + '" y2="' + y + '"/>');
      for (k = 0; k < n[i]; k++) {
        row = Math.floor(k / most); here = Math.min(most, n[i] - most * row);
        out.push('<circle cx="' + ((x0 + x1) / 2 + (k % most - (here - 1) / 2) * d).toFixed(1) + '" cy="' + (y - 3 - 4.6 * row).toFixed(1) + '" r="2" fill="' + DISC + '"/>');
      }
      out.push(text("num", x1 + 3, y + 4, n[i], "start"));
    });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = shares(MANY, v.kt), b = shares([0, 1, 3], v.kt);
      return { low: 100 * (1 - Math.exp(-1 / v.kt)), gap: 100 * b[0], top: 100 * b[2], say: v.kt < 0.4 ? "cold" : v.kt < 2 ? "warm" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      side(out, 8, 176, [0, 1, 2, 3, 4, 5, 6], whole(shares(MANY, v.kt)));
      side(out, 206, 374, [0, 1, 3], whole(shares([0, 1, 3], v.kt)));
      out.push(text("lab", 92, FOOT + 24, vi ? "bậc bằng nhau" : "equal steps"));
      out.push(text("lab", 290, FOOT + 24, vi ? "các mức 0, 1 và 3" : "levels 0, 1 and 3"));
      return out.join("");
    }
  };
})());
