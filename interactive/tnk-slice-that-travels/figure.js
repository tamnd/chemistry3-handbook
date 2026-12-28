/* T6, chapter 1: one slice of a tube, moved by hand, with a hundred molecules in it and the curve that it writes. */
chbFigure("tnk-slice-that-travels", (function () {
  var W = 440, H = 290, L = 44, R = 424, TOP = 150, FOOT = 246, END = 4;

  function px(n) { return L + (R - L) * n / END; }
  function py(s) { return FOOT - (FOOT - TOP) * s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var left = 100 * Math.exp(-v.n);
      return { left: left, done: 100 - left, half: v.n / Math.LN2, say: v.n === 0 ? "start" : left < 5 ? "end" : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, d = "", x = px(v.n),
        x0 = Math.min(Math.max(x - 45, L), R - 90), full = Math.round(m.left);
      [0, 50, 100].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y / 100)) + '" x2="' + R + '" y2="' + t.f2(py(y / 100)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y / 100) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 1, 2, 3, 4].forEach(function (n) { out.push('<text class="num" x="' + t.f2(px(n)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + n + "</text>"); });
      for (i = 0; i <= 60; i++) d += (i ? "L" : "M") + t.f2(px(END * i / 60)) + " " + t.f2(py(Math.exp(-END * i / 60)));
      out.push('<path class="axis" d="M' + L + " " + (TOP - 6) + "V" + FOOT + "H" + (R + 6) + '"/><path class="ref" d="' + d + '"/>');
      for (d = "", i = 0; i <= 60; i++) d += (i ? "L" : "M") + t.f2(px(v.n * i / 60)) + " " + t.f2(py(Math.exp(-v.n * i / 60)));
      out.push('<path class="path" d="' + d + '"/>');
      out.push('<path class="axis" d="M' + L + " 112H" + R + "M" + L + " 128H" + R + '"/>');
      out.push('<line class="line" x1="' + t.f2(x) + '" y1="112" x2="' + t.f2(x) + '" y2="128"/><line class="ref" x1="' + t.f2(x) + '" y1="128" x2="' + t.f2(x) + '" y2="' + t.f2(py(m.left / 100)) + '"/>');
      for (i = 0; i < 100; i++) out.push('<circle class="' + (i < full ? "dot" : "ref") + '" r="2.8" cx="' + t.f2(x0 + 4.5 + 9 * (i % 10)) + '" cy="' + t.f2(16 + 9 * Math.floor(i / 10)) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(py(m.left / 100)) + '"/>');
      out.push('<text class="lab" x="6" y="' + (TOP - 12) + '" text-anchor="start">' + (vi ? "A còn lại, %" : "A left, %") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "số cơ hội đã qua" : "chances so far") + "</text>");
      return out.join("");
    },
  };
})());
