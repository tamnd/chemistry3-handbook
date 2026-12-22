/* P1, chapter 13: how 1000 molecules of nitrogen share the speeds at one temperature, by the curve of Maxwell. Bars of
   100 m/s, and the bars beyond the chosen speed in the accent. The numbers under the bars are sums over the curve, made
   here with Simpson's rule, and no program of sims/ runs. */
chbFigure("speeds-by-the-box", (function () {
  var R = 8.31446261815324, M = 0.028014, W = 400, H = 200, X0 = 34, X1 = 376, Y0 = 170, UP = 0.58, FAST = 2000;
  function f2(x) { return Math.round(100 * x) / 100; }
  function px(v) { return f2(X0 + (X1 - X0) * v / FAST); }
  function curve(v, T) {                                       // the share for each m/s
    var a = M / (2 * R * T);
    return 4 * Math.PI * Math.pow(a / Math.PI, 1.5) * v * v * Math.exp(-a * v * v);
  }
  function part(v0, v1, T) {                                   // molecules out of 1000 between two speeds
    var n = 200, h = (v1 - v0) / n, s = 0, i;
    if (v1 <= v0) return 0;
    for (i = 0; i <= n; i++) s += curve(v0 + i * h, T) * (i === 0 || i === n ? 1 : i % 2 ? 4 : 2);
    return 1000 * s * h / 3;
  }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var above = 1000 - part(0, v.v, v.T);
      return { above: Math.max(above, 0), top: Math.sqrt(2 * R * v.T / M), mean: Math.sqrt(8 * R * v.T / (Math.PI * M)),
        say: v.T > 300 ? "hot" : v.T < 300 ? "cold" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      [0, 50, 100, 150, 200, 250].forEach(function (n) {
        var y = Y0 - UP * n;
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + y + '" x2="' + X0 + '" y2="' + y + '"/>');
        out.push(text("num", X0 - 7, y + 4, t.num(n, 0), "end"));
      });
      for (k = 0; k < FAST / 100; k++) {
        var h = UP * part(100 * k, 100 * k + 100, v.T);
        out.push('<rect ' + (100 * k >= v.v ? 'class="fill-a"' : 'fill="currentColor" fill-opacity="0.22"') + ' stroke="currentColor" stroke-width="0.6" x="' + px(100 * k) +
          '" y="' + f2(Y0 - h) + '" width="' + f2(px(100) - px(0)) + '" height="' + f2(h) + '"/>');
      }
      for (k = 0; k <= FAST; k += 20) d += (k ? " L" : "M") + px(k) + "," + f2(Y0 - UP * 1e5 * curve(k, v.T));
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 8) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="18"/>');
      [0, 500, 1000, 1500, 2000].forEach(function (s) {
        out.push('<line class="tick" x1="' + px(s) + '" y1="' + Y0 + '" x2="' + px(s) + '" y2="' + (Y0 + 4) + '"/>');
        out.push(text("num", px(s), Y0 + 17, t.num(s, 0) + (s === 2000 ? " m/s" : "")));
      });
      out.push(text("lab", X0 + 8, 16, vi ? "số phân tử trong 1000" : "molecules out of 1000", "start"));
      return out.join("");
    },
  };
})());
