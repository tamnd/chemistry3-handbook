/* T2, chapter 1: folds of a cup of 80 mm, the layer and the time of the clock for sugar. */
chbFigure("stw-folds-and-time", (function () {
  var W = 440, H = 290, D = 5.2e-10, LEFT = 232, RIGHT = 424, TOP = 44, FOOT = 236, BOX = 150, BY = 62;
  var LINES = [[1, "1 s", "1 s"], [60, "1 min", "1 min"], [3600, "1 h", "1 h"], [86400, "1 day", "1 ngày"]];

  function clock(n) { var m = 0.08 / Math.pow(2, n); return m * m / (2 * D); }
  function px(n) { return LEFT + (RIGHT - LEFT) * (n + 0.5) / 15; }
  function py(s) { return FOOT - (FOOT - TOP) * (Math.log(s) / Math.LN10 + 2.5) / 9.7; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var time = clock(v.folds);
      return { layer: 80 / Math.pow(2, v.folds), time: time, say: time > 86400 ? "weeks" : time > 60 ? "hours" : "breath" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = Math.pow(2, Math.min(v.folds, 6)), h = BOX / n, i;
      out.push('<rect x="16" y="' + BY + '" width="' + BOX + '" height="' + BOX + '" fill="none" stroke="currentColor" stroke-width="1"/>');
      for (i = 0; i < n; i++) {
        out.push('<rect x="16" y="' + t.f2(BY + h * (i + 0.5)) + '" width="' + BOX + '" height="' + t.f2(h / 2) + '" fill="#9D174D"/>');
      }
      out.push('<text class="lab" x="16" y="' + (BY - 12) + '" text-anchor="start">' + (vi ? "cốc, 80 mm" : "the cup, 80 mm") + "</text>");
      out.push('<text class="num" x="16" y="' + (BY + BOX + 18) + '" text-anchor="start">' + (v.folds > 6 ? (vi ? "mịn hơn nhiều so với hình" : "much finer than drawn") : (vi ? "số dải tối: " : "dark bands: ") + n) + "</text>");
      LINES.forEach(function (l) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(l[0])) + '" x2="' + RIGHT + '" y2="' + t.f2(py(l[0])) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(l[0]) + 4) + '" text-anchor="end">' + l[vi ? 2 : 1] + "</text>");
      });
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + LEFT + '" y2="' + TOP + '"/>');
      for (i = 0; i <= 14; i++) {
        if (i % 2 === 0) { out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>"); }
        out.push('<circle class="' + (i === v.folds ? "dot" : "fill-soft") + '" r="' + (i === v.folds ? 6 : 3.5) + '" cx="' + t.f2(px(i)) + '" cy="' + t.f2(py(clock(i))) + '" stroke="currentColor" stroke-width="0.7"/>');
      }
      out.push('<text class="lab" x="' + LEFT + '" y="22" text-anchor="start">' + (vi ? "thời gian của đồng hồ" : "time of the clock") + "</text>");
      out.push('<text class="lab" x="' + (LEFT + RIGHT) / 2 + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "số lần gấp" : "number of folds") + "</text>");
      return out.join("");
    },
  };
})());
