/* T2, chapter 1: ten boxes, and a quarter of each goes to each neighbour. */
chbFigure("stw-spread-by-hand", (function () {
  var W = 440, H = 290, LEFT = 40, FOOT = 236, TOP = 40, BOX = 38;

  function row(n) {
    var a = [64, 64, 64, 64, 64, 0, 0, 0, 0, 0], k;
    function next(x, i, all) { return ((i ? all[i - 1] : x) + 2 * x + (i < 9 ? all[i + 1] : x)) / 4; }
    for (k = 0; k < n; k++) { a = a.map(next); }
    return a;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = row(v.steps), out = { first: a[0], last: a[9], flux: (a[4] - a[5]) / 4 };
      out.say = v.steps === 0 ? "edge" : a[0] - a[9] > 54 ? "soft" : a[0] - a[9] > 10 ? "slope" : "even";
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function py(c) { return FOOT - (FOOT - TOP) * c / 72; }
      for (i = 0; i <= 64; i += 32) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(i)) + '" x2="' + (LEFT + 10 * BOX) + '" y2="' + t.f2(py(i)) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      row(v.steps).forEach(function (c, k) {
        var x = LEFT + BOX * k;
        out.push('<rect class="fill-soft" x="' + (x + 2) + '" y="' + t.f2(py(c)) + '" width="' + (BOX - 4) + '" height="' + t.f2(FOOT - py(c)) + '" stroke="currentColor" stroke-width="0.8"/>');
        out.push('<text class="num" x="' + (x + BOX / 2) + '" y="' + t.f2(py(c) - 5) + '" text-anchor="middle">' + (c > 0 && c < 0.5 ? "<1".replace("<", "&lt;") : Math.round(c)) + "</text>");
        out.push('<text class="num" x="' + (x + BOX / 2) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + (k + 1) + "</text>");
      });
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + (LEFT + 10 * BOX) + '" y2="' + FOOT + '"/>');
      out.push('<line class="ref" x1="' + (LEFT + 5 * BOX) + '" y1="' + TOP + '" x2="' + (LEFT + 5 * BOX) + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="8" y="20" text-anchor="start">' + (vi ? "số phân tử trong ô" : "molecules in the box") + "</text>");
      out.push('<text class="lab" x="' + (LEFT + 5 * BOX) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "số thứ tự của ô, sau " + v.steps + " bước" : "number of the box, after " + v.steps + (v.steps === 1 ? " step" : " steps")) + "</text>");
      return out.join("");
    },
  };
})());
