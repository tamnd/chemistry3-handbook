/* F7, chapter 1: a hinge of two mirrors from the top with an arm between them, and the round of its pictures as an eye before the middle sees them; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("hinge-of-two-mirrors", (function () {
  var W = 400, H = 300, X = 200, Y = 140, R = 112;
  var LIKE = [[-0.1, 0.1], [-0.1, 0.55], [-0.3, 0.75], [-0.24, 0.81], [-0.1, 0.69], [-0.1, 0.9], [0, 1], [0.1, 0.9], [0.1, 0.69], [0.24, 0.81], [0.3, 0.75], [0.1, 0.55], [0.1, 0.1]];
  var BENT = [[-0.08, 0.1], [-0.08, 1], [0.32, 0.82], [0.28, 0.72], [0.08, 0.81], [0.08, 0.1]];

  function turned(p, deg, flip) {                               // the arm points down to the reader; deg goes against the clock
    var a = deg * Math.PI / 180, x = (flip ? -1 : 1) * p[0], y = -p[1];
    return [x * Math.cos(a) - y * Math.sin(a), x * Math.sin(a) + y * Math.cos(a)];
  }
  function half(pts, side) {                                    // what lies on one side of the upright line through the hinge
    var out = [], i, p, q, s;
    for (i = 0; i < pts.length; i++) {
      p = pts[i];
      q = pts[(i + 1) % pts.length];
      if (side * p[0] >= 0) out.push(p);
      if (p[0] * q[0] < 0) {
        s = p[0] / (p[0] - q[0]);
        out.push([0, p[1] + s * (q[1] - p[1])]);
      }
    }
    return out;
  }
  function way(pts, t) { return "M" + pts.map(function (p) { return t.f2(X + R * p[0]) + " " + t.f2(Y - R * p[1]); }).join("L") + "Z"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var whole = Math.floor(360 / v.angle), rest = 360 - whole * v.angle;
      return { slices: 360 / v.angle, rest: rest, say: rest ? "gap" : whole % 2 === 0 ? "even" : v.thing === 1 ? "like" : "kink" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], arm = v.thing === 1 ? LIKE : BENT, j, s, e, k, wedge, a, low;
      for (s = -1; s <= 1; s += 2) {                            // the chain of pictures on the right, then on the left
        for (j = 1; (j - 0.5) * v.angle < 180; j++) {
          low = (j - 0.5) * v.angle;
          e = Math.min(180, low + v.angle);
          wedge = [[0, 0]];
          for (k = 0; k <= 6; k++) wedge.push(turned([0, 1.12], s * (low + (e - low) * k / 6), false));
          out.push('<path fill="#C9D6EA" fill-opacity="' + (j % 2 ? 0.55 : 0.2) + '" d="' + way(wedge, t) + '"/>');
          a = arm.map(function (p) { return turned(p, s * j * v.angle, j % 2 === 1); });
          k = low + v.angle > 180;                              // the last slice is cut at the seam
          if (k) a = half(a, s);
          if (a.length > 2) out.push('<path fill="#8FA5C6" stroke="' + (k ? "#8FA5C6" : "#334155") + '" stroke-width="0.8" d="' + way(a, t) + '"/>');
        }
      }
      out.push('<path fill="#334155" d="' + way(arm.map(function (p) { return turned(p, 0, false); }), t) + '"/>');
      if (m.say === "gap" || m.say === "kink") out.push('<line x1="' + X + '" y1="' + Y + '" x2="' + X + '" y2="' + t.f2(Y - 1.17 * R) + '" stroke="#BE123C" stroke-width="2.6"/>');
      for (s = -1; s <= 1; s += 2) {
        a = turned([0, 1.3], s * v.angle / 2, false);
        out.push('<line x1="' + X + '" y1="' + Y + '" x2="' + t.f2(X + R * a[0]) + '" y2="' + t.f2(Y - R * a[1]) + '" stroke="#B45309" stroke-width="5" stroke-linecap="round"/>');
      }
      return out.join("");
    },
  };
})());
