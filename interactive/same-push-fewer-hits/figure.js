/* P1, chapter 13: one gas at 300 K and at another temperature, with the room that keeps the pressure. Under each box a mark
   for each hit on the piston in 100 ps, as high as the push of the hit. Each ball goes to and fro between the walls and does
   not notice the others, so its way is exact. The start (places over the length and the height, velocities in nm/ps at
   300 K) is the table of figs/P1/_p1_13_box.py. The readout has the means over a long time. The accent is the push. */
chbFigure("same-push-fewer-hits", (function () {
  var HIGH = 20, AREA = 20 * 3.45, MASS = 28.014, BAR = 1e5 / 6022.14076, END = 100, LONG = 24;    // nm, nm^2, u, bar, ps, nm
  var W = 400, H = 176, PX = 3.4, UP = 0.67;
  var CROWD = [
    [0.4033, 0.1407, -0.4651, 0.17], [0.7087, 0.0363, 0.2984, 0.3678], [0.2896, 0.203, -0.2984, 0.0867],
    [0.0994, 0.399, -0.0477, -0.4651], [0.951, 0.6945, -0.1271, 0.5398], [0.5614, 0.6922, 0.0285, 0.2419],
    [0.6385, 0.2257, 0.4651, -0.2166], [0.5738, 0.2355, -0.2419, -0.1066], [0.4763, 0.0698, 0.3678, -0.3309],
    [0.1375, 0.0416, -0.5398, -0.2984], [0.3211, 0.1494, 0.1482, -0.2419], [0.7268, 0.7418, 0.269, -0.1271],
    [0.8911, 0.3467, -0.0095, -0.0867], [0.8731, 0.3542, 0.0095, -0.6795], [0.9304, 0.3516, -0.6795, -0.067],
    [0.0444, 0.251, -0.2166, 0.4651], [0.7285, 0.9238, -0.3678, -0.4112], [0.6657, 0.9234, 0.6795, 0.067],
    [0.6202, 0.9152, -0.0285, 0.1271], [0.6321, 0.7113, 0.3309, 0.269], [0.1412, 0.6455, -0.0867, -0.0285],
    [0.6211, 0.5713, 0.0867, 0.2166], [0.7756, 0.413, 0.1271, -0.3678], [0.0271, 0.6891, -0.1482, 0.4112],
    [0.9042, 0.5311, 0.1066, 0.1066], [0.1454, 0.7425, 0.0477, 0.2984], [0.3807, 0.7246, 0.067, -0.5398],
    [0.5487, 0.6135, 0.2419, 0.1927], [0.6039, 0.4877, -0.4112, 0.0095], [0.5475, 0.7169, 0.4112, 0.0477],
    [0.3922, 0.7434, -0.269, -0.269], [0.8651, 0.7019, -0.1927, -0.0477], [0.4008, 0.1693, -0.3309, -0.1482],
    [0.8586, 0.2623, 0.17, 0.1482], [0.3367, 0.665, -0.17, 0.3309], [0.6207, 0.6779, -0.067, -0.0095],
    [0.8358, 0.5882, 0.1927, -0.1927], [0.135, 0.6567, -0.1066, 0.0285], [0.1841, 0.9061, 0.5398, 0.6795],
    [0.7191, 0.0889, 0.2166, -0.17]];
  function fold(u, side) { u = ((u % (2 * side)) + 2 * side) % (2 * side); return u > side ? 2 * side - u : u; }
  // The hits on the piston up to 100 ps: the time (ps) and the push (u nm/ps) of each, and the means over a long time.
  function run(L, T) {
    var k = Math.sqrt(T / 300), hits = [], one = 0, two = 0;
    CROWD.forEach(function (b) {
      var v = b[2] * k, a = v > 0 ? b[0] * L : 2 * L - b[0] * L, w = Math.abs(v), t = ((3 * L - a) % (2 * L)) / w;
      for (; t <= END; t += 2 * L / w) hits.push([t, 2 * MASS * w]);
      one += w;
      two += w * w;
    });
    return { hits: hits, rate: 1000 * one / (2 * L), push: 2 * MASS * two / one, bar: MASS * two / (L * AREA) * BAR };
  }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="middle">' + s + "</text>"; }
  function f2(x) { return Math.round(100 * x) / 100; }
  // The box with its lower left corner at (x, low), after the time t, and its piston.
  function box(out, x, low, L, T, t, ball) {
    var wall = x + L * PX, top = low - HIGH * PX, k = Math.sqrt(T / 300), r = 1.4;
    out.push('<path class="glass" d="M' + f2(wall + 16) + "," + top + " L" + x + "," + top + " L" + x + "," + low + " L" + f2(wall + 16) + "," + low + '"/>');
    out.push('<rect class="ground" x="' + f2(wall) + '" y="' + (top + 0.7) + '" width="4.5" height="' + (HIGH * PX - 1.4) + '"/>');
    CROWD.forEach(function (b) {
      var p = fold(b[0] * L + b[2] * k * t, L) * PX, q = fold(b[1] * HIGH + b[3] * k * t, HIGH) * PX;
      p = Math.min(Math.max(p, r + 0.7), L * PX - r - 0.5);
      q = Math.min(Math.max(q, r + 0.7), HIGH * PX - r - 0.7);
      out.push("<circle " + ball + ' cx="' + f2(x + p) + '" cy="' + f2(low - q) + '" r="' + r + '"/>');
    });
  }
  // A mark for each hit up to the time t, on a line from x0 to x0 + wide at the height y0.
  function counter(out, x0, y0, wide, hits, t) {
    out.push('<line class="axis" x1="' + x0 + '" y1="' + y0 + '" x2="' + (x0 + wide) + '" y2="' + y0 + '"/>');
    [0, 50, 100].forEach(function (at) {
      var p = x0 + wide * at / END;
      out.push('<line class="tick" x1="' + p + '" y1="' + y0 + '" x2="' + p + '" y2="' + (y0 + 4) + '"/>');
      out.push(text("num", p, y0 + 15, at + (at ? " ps" : "")));
    });
    hits.forEach(function (h) {
      var p = f2(x0 + wide * h[0] / END);
      if (h[0] <= t) out.push('<line class="force" x1="' + p + '" y1="' + y0 + '" x2="' + p + '" y2="' + f2(y0 - UP * h[1]) + '"/>');
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = run(LONG, 300), L = LONG * v.T / 300, b = run(L, v.T);
      return { rate: b.rate / a.rate, push: b.push / a.push, bar: b.bar, L: L, hits: b.hits.length,
        say: v.T > 300 ? "hot" : v.T < 300 ? "cold" : "same" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], low = 24 + HIGH * PX, y0 = low + 56;
      [[6, 300, LONG, 'fill="currentColor" fill-opacity="0.75"'], [138, v.T, m.L, 'class="dot-a"']].forEach(function (b) {
        out.push(text("lab", b[0] + b[2] * PX / 2, 15, t.num(b[1], 0) + " K"));
        box(out, b[0], low, b[2], b[1], v.t, b[3]);
        counter(out, b[0], y0, 98, run(b[2], b[1]).hits, v.t);
      });
      return out.join("");
    },
  };
})());
