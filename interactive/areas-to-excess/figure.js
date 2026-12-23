/* A2, chapter 12: two lines of one group in a sample with both hands, their areas and the excess. See figure.yaml. */
chbFigure("areas-to-excess", (function () {
  var W = 420, H = 250, BASE = 205, HIGH = 160, BLUE = "#1D4ED8", INK = "#5A6470", PLACES = [-14, 14], WIDE = 2.6, REACH = 34;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function x(p) { return 20 + 380 * (p + REACH) / (2 * REACH); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.share, b = 100 - v.share;
      return { left: a, right: b, excess: 100 * (a - b) / (a + b), say: a === 50 ? "half" : a * b === 0 ? "pure" : a > 50 ? "left" : "right" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], path = [], k, p, y, areas = [m.left, m.right];
      for (k = 0; k <= 680; k++) {
        p = -REACH + k / 10; y = 0;
        areas.forEach(function (a, i) { y += a / 100 / (1 + Math.pow((p - PLACES[i]) / (WIDE / 2), 2)); });
        path.push((k ? "L" : "M") + t.f2(x(p)) + " " + t.f2(BASE - HIGH * y));
      }
      out.push('<line x1="20" x2="400" y1="' + BASE + '" y2="' + BASE + '" stroke-width="1" style="' + ink("stroke", INK) + '"/>');
      out.push('<path d="' + path.join("") + '" fill="none" stroke-width="2" style="' + ink("stroke", BLUE) + '"/>');
      areas.forEach(function (a, i) {
        out.push('<text class="lab" x="' + t.f2(x(PLACES[i])) + '" y="' + t.f2(BASE - HIGH * a / 100 - 9) + '" text-anchor="middle">' + t.num(a, 0) + "</text>");
        out.push('<text class="lab" x="' + t.f2(x(PLACES[i])) + '" y="' + (BASE + 20) + '" text-anchor="middle">' + (i ? "2" : "1") + "</text>");
      });
      return out.join("");
    },
  };
})());
