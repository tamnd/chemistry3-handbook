/* T6, chapter 13: the cells in a flowing tank in the four days after the flow was changed from 0.45 1/h to a new value. See figure.yaml. */
chbFigure("fgt-turn-up-the-flow", (function () {
  var W = 440, H = 290, L = 40, R = 424, TOP = 34, FOOT = 232, MU = 0.5, HALF = 0.1, FEED = 10, YIELD = 0.5, STEP = 0.01;
  var CELL = "stroke:color-mix(in srgb, #2B7A3D 78%, var(--ink, #1a1a1a))";
  function slope(d, x, s) { var g = MU * s / (HALF + s) * x; return [g - d * x, d * (FEED - s) - g / YIELD]; }
  /* Cells at each full hour from 0 to 96, in small steps with four slopes each. */
  function run(d) {
    var x = 4.55, s = 0.9, out = [x], h, i, a, b, c, e;
    for (h = 1; h <= 96; h++) {
      for (i = 0; i < 100; i++) {
        a = slope(d, x, s); b = slope(d, x + STEP / 2 * a[0], s + STEP / 2 * a[1]);
        c = slope(d, x + STEP / 2 * b[0], s + STEP / 2 * b[1]); e = slope(d, x + STEP * c[0], s + STEP * c[1]);
        x += STEP / 6 * (a[0] + 2 * b[0] + 2 * c[0] + e[0]); s += STEP / 6 * (a[1] + 2 * b[1] + 2 * c[1] + e[1]);
      }
      out.push(x);
    }
    return out;
  }
  function px(h) { return L + (R - L) * h / 96; }
  function py(x) { return FOOT - (FOOT - TOP) * x / 5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = run(v.flow), d = v.flow;
      return { run: r, shift: r[8], day: r[24], days: r[96], say: d < 0.445 ? "less" : d < 0.455 ? "same" : d < 0.495 ? "holds" : d < 0.605 ? "slow" : "fast" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 1, 2, 3, 4, 5].forEach(function (x) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(x)) + '" x2="' + R + '" y2="' + t.f2(py(x)) + '"/>');
        out.push('<text class="num" x="' + (L - 7) + '" y="' + t.f2(py(x) + 4) + '" text-anchor="end">' + x + "</text>");
      });
      [0, 24, 48, 72, 96].forEach(function (h) { out.push('<text class="num" x="' + t.f2(px(h)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + h + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 6) + "V" + FOOT + "H" + R + '"/>');
      out.push('<line class="ref" x1="' + L + '" y1="' + t.f2(py(4.55)) + '" x2="' + R + '" y2="' + t.f2(py(4.55)) + '"/>');
      m.run.forEach(function (x, h) { d += (d ? "L" : "M") + t.f2(px(h)) + " " + t.f2(py(x)); });
      out.push('<path fill="none" style="' + CELL + '" stroke-width="2.8" d="' + d + '"/>');
      [8, 24, 96].forEach(function (h) { out.push('<circle class="dot" cx="' + t.f2(px(h)) + '" cy="' + t.f2(py(m.run[h])) + '" r="4.5"/>'); });
      out.push('<text class="lab" x="6" y="16" text-anchor="start">' + (vi ? "tế bào, g/L" : "cells, g/L") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="16" text-anchor="end">' + (vi ? "đường đứt: trước khi đổi, 0,45 1/h" : "dashed: before the change, 0.45 1/h") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "số giờ sau khi đổi dòng chảy" : "hours after the change") + "</text>");
      return out.join("");
    },
  };
})());
