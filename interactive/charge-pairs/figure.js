/* S13, chapter 1: two charges and the push or the pull between them; see figure.yaml. Plus is red and minus is blue, each with
   its sign (figs/S13/_s13.py), mixed with the ink of the page so that they are light on a dark page. */
chbFigure("charge-pairs", (function () {
  var W = 400, H = 144, MINUS = "#1D4ED8", PLUS = "#BE123C", X = 90, STEP = 62, Y = 84, LONG = 80;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function ball(x, q) {
    var s = '<circle cx="' + x + '" cy="' + Y + '" r="14" ' + ink("fill", q > 0 ? PLUS : MINUS) + "/>" +
      '<line x1="' + (x - 7) + '" y1="' + Y + '" x2="' + (x + 7) + '" y2="' + Y + '" stroke="#fff" stroke-width="3"/>';
    return q > 0 ? s + '<line x1="' + x + '" y1="' + (Y - 7) + '" x2="' + x + '" y2="' + (Y + 7) + '" stroke="#fff" stroke-width="3"/>' : s;
  }
  // a filled arrow of the length w from x at the height y, to the right (s = 1) or to the left (s = -1); a short one is all head
  function arrow(x, y, s, w, f2) {
    var tip = Math.min(9, w), h = Math.max(4, tip * 2 / 3), b = 2.5;
    var p = [[0, -b], [w - tip, -b], [w - tip, -h], [w, 0], [w - tip, h], [w - tip, b], [0, b]];
    return '<polygon fill="currentColor" points="' + p.map(function (q) { return f2(x + s * q[0]) + "," + f2(y + q[1]); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pull = v.a * v.b < 0, times = v.d * v.d;
      return { force: 1 / times, times: times, say: (v.d > 1 ? "far" : "") + (pull ? "pull" : "push") };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x = X + STEP * v.d, s = v.a * v.b < 0 ? 1 : -1;
      out.push('<line class="ref" x1="' + X + '" y1="' + (Y + 26) + '" x2="' + (X + 4 * STEP) + '" y2="' + (Y + 26) + '"/>');
      for (i = 0; i <= 4; i++) {
        out.push('<line class="ref" x1="' + (X + i * STEP) + '" y1="' + (Y + 22) + '" x2="' + (X + i * STEP) + '" y2="' + (Y + 30) + '"/>');
        out.push('<text class="lab" x="' + (X + i * STEP) + '" y="' + (Y + 44) + '" text-anchor="middle">' + i + "</text>");
      }
      // each arrow has a row for itself, so that the two of a pull do not meet at one step
      out.push(arrow(X, Y - 46, s, LONG * m.force, t.f2) + arrow(x, Y - 27, -s, LONG * m.force, t.f2));
      out.push(ball(X, v.a) + ball(x, v.b));
      return out.join("");
    },
  };
})());
