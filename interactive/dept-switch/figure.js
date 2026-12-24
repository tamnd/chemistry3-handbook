/* A2, chapter 6: linalool in three traces. SHIFT is the list of record 1138 of the BMRB, and HYDROGEN the number of hydrogen atoms on each carbon. All lines have one
   height, because a height counts nothing. */
chbFigure("dept-switch", (function () {
  var W = 420, H = 258, X0 = 16, X1 = 404, ZERO = 132, UP = 74, RULER = 222, TEAL = "#0F6868";
  var SHIFT = [145.0, 132.01, 124.28, 111.7, 73.51, 42.0, 27.89, 25.72, 22.79, 17.71], HYDROGEN = [1, 0, 1, 2, 0, 2, 3, 3, 2, 3];
  var WAY = [[1, 1, 1, 1], [0, 1, 0, 0], [0, 1, -1, 1]];

  function X(s) { return X1 - (X1 - X0) * s / 160; }
  function sign(n, x, y) {                        // a cross, a filled circle, a triangle downward, a ring
    if (n === 0) return '<path fill="none" stroke="#1F2328" stroke-width="2.2" d="M' + (x - 6) + " " + (y - 6) + "l12 12m0-12l-12 12" + '"/>';
    if (n === 2) return '<path fill="#1F2328" d="M' + (x - 7) + " " + (y - 5) + 'h14l-7 12Z"/>';
    return '<circle stroke="#1F2328" stroke-width="2" fill="' + (n === 1 ? "#1F2328" : "#FFFFFF") + '" cx="' + x + '" cy="' + y + '" r="6"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = HYDROGEN[v.line - 1];
      return { shift: SHIFT[v.line - 1], way: WAY[v.trace][n], say: v.guess < 0 ? "ask" : v.guess === n ? "right" + n : "wrong" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x = +X(m.shift).toFixed(2);
      out.push('<text class="lab" x="14" y="20">' + (v.trace ? "DEPT-" + (v.trace === 1 ? 90 : 135) : vi ? "mọi nguyên tử carbon" : "all carbon atoms") + "</text>");
      out.push('<path class="ref" d="M' + x + " " + (ZERO - UP - 6) + "V" + RULER + '"/><path fill="#1F2328" d="M' + (x - 5) + " " + (RULER - 9) + 'h10l-5 8Z"/>');
      out.push('<path fill="none" stroke="' + TEAL + '" stroke-width="1.2" d="M' + X0 + " " + ZERO + "H" + X1 + '"/>');
      SHIFT.forEach(function (s, i) {
        var way = WAY[v.trace][HYDROGEN[i]];
        if (way) out.push('<path fill="none" stroke="' + TEAL + '" stroke-width="' + (i === v.line - 1 ? 3.6 : 1.8) + '" d="M' + t.f2(X(s)) + " " + ZERO + "v" + -UP * way + '"/>');
      });
      if (v.guess >= 0) out.push(sign(v.guess, x, ZERO - UP - 18));
      out.push('<path class="axis" d="M' + X0 + " " + RULER + "H" + X1 + '"/>');
      for (k = 0; k <= 150; k += 50) out.push('<path class="tick" d="M' + t.f2(X(k)) + " " + RULER + 'v4"/><text class="num" x="' + t.f2(X(k)) + '" y="' + (RULER + 16) + '" text-anchor="middle">' + k + "</text>");
      out.push('<text class="lab" x="' + W / 2 + '" y="' + (RULER + 32) + '" text-anchor="middle">' + (vi ? "độ chuyển dịch của carbon, ppm" : "shift of the carbon in ppm") + "</text>");
      return out.join("");
    },
  };
})());
