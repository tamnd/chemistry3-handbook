/* P1, chapter 13: forty balls in a box with a piston. Left the box, right the counter: a mark for each hit on the piston in
   100 ps, as high as the push of the hit. Each ball goes to and fro between the walls and does not notice the others, so its
   way is exact. The start (places over the length and the height, velocities in nm/ps at 300 K) is the table of
   figs/P1/_p1_13_box.py. The readout has the means over a long time. The accent is the push. */
chbFigure("press-the-box", (function () {
  var HIGH = 20, AREA = 20 * 3.45, MASS = 28.014, BAR = 1e5 / 6022.14076, END = 100;               // nm, nm^2, u, bar, ps
  var W = 400, H = 150, PX = 4, UP = 1.1;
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
      var r = run(v.L, 300), n = r.hits.filter(function (h) { return h[0] <= v.t; }).length;
      return { hits: n, rate: r.rate, push: r.push * 0.166053907, bar: r.bar, product: r.bar * v.L,
        say: v.L < 24 ? "less" : v.L > 24 ? "more" : "start" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], low = 32 + HIGH * PX;
      out.push(text("lab", 82, 18, vi ? "40 quả cầu trong hộp" : "40 balls in a box"));
      out.push(text("lab", 300, 18, vi ? "mỗi lần va vào pít-tông" : "each hit on the piston"));
      box(out, 6, low, v.L, 300, v.t, 'fill="currentColor" fill-opacity="0.75"');
      out.push(text("num", 6 + v.L * PX / 2, low + 15, t.num(v.L, 0) + " nm"));
      counter(out, 212, low, 172, run(v.L, 300).hits, v.t);
      return out.join("");
    },
  };
})());
