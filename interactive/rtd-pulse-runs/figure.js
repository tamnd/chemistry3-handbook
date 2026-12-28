/* T6, chapter 7: a pulse at the outlet of one or more tanks in a row, with the part that has left. Time in units of the space time. */
chbFigure("rtd-pulse-runs", (function () {
  var W = 440, H = 290, L = 40, R = 424, FOOT = 236, TOP = 34, END = 3, HIGH = 1.9;

  function px(x) { return L + (R - L) * x / END; }
  function py(y) { return FOOT - (FOOT - TOP) * y / HIGH; }
  function e(n, x) {                                                                        /* E in units of 1/tau for n equal tanks */
    var i, s;
    if (x === 0) return n === 1 ? 1 : 0;
    for (s = n * Math.log(n) + (n - 1) * Math.log(x) - n * x, i = 2; i < n; i++) s -= Math.log(i);
    return Math.exp(s);
  }
  function out(n, x) { for (var i = 1, a = Math.exp(-n * x), s = a; i < n; i++) { a *= n * x / i; s += a; } return 1 - s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gone = 100 * out(v.n, v.x);
      return { gone: gone, stay: 100 - gone, high: e(v.n, v.x), say: v.x === 0 ? "start" : gone < 1 ? "none" : gone < 50 ? "early" : gone < 99 ? "late" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x, d = "", f = "";
      [0, 0.5, 1, 1.5].forEach(function (y) {
        s.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        s.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, y % 1 ? 1 : 0) + "</text>");
      });
      [0, 1, 2, 3].forEach(function (y) { s.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      for (x = 0.0125; x < v.x; x += 0.025) f += "M" + t.f2(px(x)) + " " + FOOT + "V" + t.f2(py(e(v.n, x)));
      if (f) s.push('<path class="path" d="' + f + '"/>');
      for (i = 0; i <= 150; i++) d += (i ? "L" : "M") + t.f2(px(END * i / 150)) + " " + t.f2(py(e(v.n, END * i / 150)));
      s.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 8) + '"/><path class="line" d="' + d + '"/>');
      s.push('<line class="ref" x1="' + t.f2(px(1)) + '" y1="' + FOOT + '" x2="' + t.f2(px(1)) + '" y2="' + TOP + '"/>');
      s.push('<circle class="dot" r="5" cx="' + t.f2(px(v.x)) + '" cy="' + t.f2(py(m.high)) + '"/>');
      s.push('<text class="lab" x="6" y="15" text-anchor="start">' + (vi ? "E(t), đơn vị 1/τ" : "E(t), in units of 1/τ") + "</text>");
      s.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "thời gian, đơn vị τ" : "time, in units of τ") + "</text>");
      return s.join("");
    },
  };
})());
