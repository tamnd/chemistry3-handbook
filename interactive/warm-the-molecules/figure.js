/* Q1, chapter 4: the share of the level J of CO is (2J + 1) exp(-B J(J + 1)/kT) over the sum, with B = 1.92253 per centimetre, as `shares` in figs/Q1/_q1_04.py. */
chbFigure("warm-the-molecules", (function () {
  var W = 420, H = 246, X0 = 42, X1 = 410, Y0 = 202, YT = 34, LAST = 40, B = 1.93128087 - 0.01750441 / 2, KB = 0.695034800, PURPLE = "#6D28D9";

  function shares(kelvin) {
    var w = [], sum = 0, j;
    for (j = 0; j < 120; j++) { w.push((2 * j + 1) * Math.exp(-B * j * (j + 1) / (KB * kelvin))); sum += w[j]; }
    return w.map(function (x) { return 100 * x / sum; });
  }
  function X(j) { return X0 + (X1 - X0) * (j + 0.8) / (LAST + 1.6); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = shares(v.k), hill = p.indexOf(Math.max.apply(null, p));
      return { hill: hill, share: p[hill], many: p.filter(function (x) { return x >= 1; }).length, say: v.k < 30 ? "cold" : v.k < 275 ? "cool" : v.k <= 345 ? "room" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = shares(v.k), warm = shares(298.15), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], j, d = "";
      var top = 1.12 * Math.max(m.share, warm[7]), step = top > 30 ? 10 : top > 12 ? 5 : 2;
      function Y(s) { return Y0 - (Y0 - YT) * s / top; }
      for (j = 0; j < top; j += step) out.push('<path class="grid" d="M' + X0 + " " + t.f2(Y(j)) + "H" + X1 + '"/>', text("num", X0 - 6, Y(j) + 3.5, String(j), "end"));
      for (j = 0; j <= LAST; j++) {
        out.push('<rect fill="' + PURPLE + '" fill-opacity="' + (j === m.hill ? 1 : 0.5) + '" x="' + t.f2(X(j) - 3) + '" y="' + t.f2(Y(p[j])) + '" width="6" height="' + t.f2(Y0 - Y(p[j])) + '"/>');
        d += (j ? "L" : "M") + t.f2(X(j)) + " " + t.f2(Y(warm[j]));
        if (j % 10 === 0) out.push('<path class="tick" d="M' + t.f2(X(j)) + " " + Y0 + 'v4"/>', text("num", X(j), Y0 + 16, String(j)));
      }
      out.push('<path class="alt" d="' + d + '"/>', '<path class="axis" d="M' + X0 + " " + YT + "V" + Y0 + "H" + X1 + '"/>');
      out.push(text("lab", 8, 20, vi ? "phần của mỗi mức, %" : "share of each level, %", "start"), text("lab", (X0 + X1) / 2, Y0 + 34, (vi ? "mức " : "level ") + '<tspan font-style="italic">J</tspan>'));
      out.push(text("lab", X1, 58, t.num(v.k, 0) + " K", "end", ' style="font-size:17px"'), text("lab", X1, 76, vi ? "nét đứt: 25 °C" : "dashed: 25 °C", "end"));
      return out.join("");
    },
  };
})());
