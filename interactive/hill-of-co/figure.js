/* P5, chapter 3: the crowd of CO in the levels J, (2J + 1) exp(-F(J)/kT) over the sum, and below each level the line that starts from it. The strength of a line is the crowd times
   (J + 1)/(2J + 1) times its place times 1 - exp(-place/kT), as `turning_lines` in figs/P5/_p5_numbers.py. */
chbFigure("hill-of-co", (function () {
  var W = 420, H = 300, X0 = 42, X1 = 410, YT = 36, Y0 = 150, ZT = 196, Z0 = 256, LAST = 45, MHZ = 29979.2458, B = 57635.968 / MHZ, D = 0.18349 / MHZ, KB = 0.695034800, GREEN = "#0F766E", RUST = "#C2410C";

  function gas(kelvin) {
    var w = [], s = [], sum = 0, big = 0, j, x, p, h = KB * kelvin;
    for (j = 0; j < 110; j++) { x = j * (j + 1); w.push((2 * j + 1) * Math.exp(-(B * x - D * x * x) / h)); sum += w[j]; }
    for (j = 0; j < 110; j++) {
      p = 2 * B * (j + 1) - 4 * D * Math.pow(j + 1, 3);
      s.push(w[j] * (j + 1) / (2 * j + 1) * p * (1 - Math.exp(-p / h)));
      big = Math.max(big, s[j]);
    }
    return { crowd: w.map(function (y) { return 100 * y / sum; }), lines: s.map(function (y) { return y / big; }) };
  }
  function top(list) { return list.indexOf(Math.max.apply(null, list)); }
  function X(j) { return X0 + (X1 - X0) * (j + 0.8) / (LAST + 1.6); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gas(v.k), a = top(g.crowd);
      return { hill: a, share: g.crowd[a], tooth: top(g.lines), low: g.crowd[0], say: v.k < 30 ? "cloud" : v.k < 250 ? "cool" : v.k <= 350 ? "room" : "hot" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = gas(v.k), high = 1.15 * m.share, step = high > 30 ? 10 : high > 12 ? 5 : 2, j, h, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function Y(s) { return Y0 - (Y0 - YT) * s / high; }
      for (j = 0; j < high; j += step) out.push('<path class="grid" d="M' + X0 + " " + t.f2(Y(j)) + "H" + X1 + '"/>', text("num", X0 - 6, Y(j) + 3.5, String(j), "end"));
      for (j = 0; j <= LAST; j++) {
        out.push('<rect fill="' + GREEN + '" fill-opacity="' + (j === m.hill ? 1 : 0.45) + '" x="' + t.f2(X(j) - 2.8) + '" y="' + t.f2(Y(g.crowd[j])) + '" width="5.6" height="' + t.f2(Y0 - Y(g.crowd[j])) + '"/>');
        h = (Z0 - ZT) * g.lines[j];
        if (h > 0.2) out.push('<path stroke="' + RUST + '" stroke-width="' + (j === m.tooth ? 3.4 : 1.7) + '" d="M' + t.f2(X(j)) + " " + Z0 + "v" + t.f2(-h) + '"/>');
        if (j % 10 === 0) out.push('<path class="tick" d="M' + t.f2(X(j)) + " " + Y0 + "v4M" + t.f2(X(j)) + " " + Z0 + 'v4"/>', text("num", X(j), Y0 + 15, String(j)), text("num", X(j), Z0 + 15, t.num(2 * B * (j + 1) - 4 * D * Math.pow(j + 1, 3), 1)));
      }
      out.push('<path class="axis" d="M' + X0 + " " + YT + "V" + Y0 + "H" + X1 + "M" + X0 + " " + Z0 + "H" + X1 + '"/>');
      out.push(text("lab", 8, 20, vi ? "phần phân tử ở mỗi mức, %" : "crowd in each level, %", "start"), text("lab", X1, Y0 + 30, (vi ? "mức " : "level ") + '<tspan font-style="italic">J</tspan>', "end"));
      out.push(text("lab", 8, 188, vi ? "vạch xuất phát từ mức ngay phía trên" : "the line that starts from the level above it", "start"), text("lab", X1, Z0 + 34, vi ? "vị trí, cm⁻¹" : "place, cm⁻¹", "end"));
      out.push(text("lab", X1, 56, t.num(v.k, 0) + " K", "end", ' style="font-size:17px"'));
      return out.join("");
    },
  };
})());
