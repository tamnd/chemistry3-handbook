/* M2, Chapter 14: quartz seen along its main axis, from the cold to the hot form; see figure.yaml. */
chbFigure("quartz-turns", (function () {
  var W = 440, H = 350, FLIP = 573, SCALE = 28, REACH = 5.4, LINE = "#1F2328", S3 = Math.sqrt(3) / 2;
  // K, a, c, x of silicon, x, y and z of oxygen: entries 9005017 to 9005024 (cold) and 9005025 to 9005033 (hot) of the Crystallography Open Database.
  var COLD = [[298, 4.9137, 5.4047, 0.4697, 0.4133, 0.2672, 0.1188], [398, 4.9209, 5.4091, 0.4709, 0.4138, 0.2654, 0.1206], [498, 4.9297, 5.4151, 0.4723, 0.4141, 0.263, 0.1224], [597, 4.9384, 5.4213, 0.474, 0.4149, 0.26, 0.1246],
    [697, 4.9509, 5.4285, 0.4764, 0.4157, 0.2555, 0.1281], [773, 4.9628, 5.436, 0.4791, 0.4159, 0.2503, 0.1321], [813, 4.9728, 5.4425, 0.4816, 0.4173, 0.2474, 0.1363], [838, 4.9841, 5.45, 0.4855, 0.4174, 0.2397, 0.1422]];
  var Z = 1 / 6;
  var HOT = [[848, 4.9965, 5.457, 0.5, 0.4152, 0.2076, Z], [854, 4.9968, 5.4576, 0.5, 0.4157, 0.20785, Z], [859, 4.9973, 5.4572, 0.5, 0.4153, 0.20765, Z], [869, 4.9971, 5.4574, 0.5, 0.4155, 0.20775, Z], [891, 4.9972, 5.4569, 0.5, 0.4155, 0.20775, Z],
    [920, 4.9972, 5.4571, 0.5, 0.4149, 0.20745, Z], [972, 4.9977, 5.4564, 0.5, 0.4159, 0.20795, Z], [1012, 4.9964, 5.4543, 0.5, 0.415, 0.2075, Z], [1078, 4.9965, 5.4546, 0.5, 0.4157, 0.20785, Z]];
  var MOVES = [
    function (x, y, z) { return [x, y, z]; }, function (x, y, z) { return [y, x, 2 / 3 - z]; }, function (x, y, z) { return [-y, x - y, 2 / 3 + z]; },
    function (x, y, z) { return [-x, -x + y, 1 / 3 - z]; }, function (x, y, z) { return [-x + y, -x, 1 / 3 + z]; }, function (x, y, z) { return [x - y, -y, -z]; }];

  // Between two records the numbers are put on a straight line. Outside the records of a form its nearest record counts.
  function quartz(t) {
    var all = t > FLIP ? HOT : COLD, k = t + 273, i = 1, s;
    while (i < all.length - 1 && all[i][0] < k) i++;
    s = Math.max(0, Math.min(1, (k - all[i - 1][0]) / (all[i][0] - all[i - 1][0])));
    return all[i].map(function (b, n) { return all[i - 1][n] + s * (b - all[i - 1][n]); });
  }
  function flat(q, p) { return [q[1] * (p[0] - p[1] / 2), q[1] * p[1] * S3, q[2] * p[2]]; }
  function around(q, si, oxygen) {
    return oxygen.filter(function (o) { return Math.sqrt(Math.pow(o[0] - si[0], 2) + Math.pow(o[1] - si[1], 2) + Math.pow(o[2] - si[2], 2)) < 2; });
  }
  function every(q, place, n) {
    var out = [];
    MOVES.forEach(function (move) {
      var p = move(place[0], place[1], place[2]), i, j, k;
      p = p.map(function (u) { u -= Math.floor(u); return u > 1 - 1e-9 ? 0 : u; });
      for (i = -n; i <= n; i++) for (j = -n; j <= n; j++) for (k = -1; k <= 1; k++) {
        var x = flat(q, [p[0] + i, p[1] + j, p[2] + k]);
        if (out.every(function (y) { return Math.abs(y[0] - x[0]) + Math.abs(y[1] - x[1]) + Math.abs(y[2] - x[2]) > 1e-3; })) out.push(x);
      }
    });
    return out;
  }
  // The turn of a tetrahedron about its twofold axis, which points along x. It is zero in the hot form.
  function tilt(q) {
    var si = flat(q, [q[3], 0, 0]), a = around(q, si, every(q, [q[4], q[5], q[6]], 1)).map(function (o) { return (Math.atan2(o[2] - si[2], o[1] - si[1]) * 180 / Math.PI + 360) % 180; }), mid;
    a.sort(function (u, w) { return u - w; });
    mid = (a[0] + a[a.length - 1]) / 2 % 90;
    return Math.min(mid, 90 - mid);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = quartz(v.t), a = tilt(q);
      return { turn: a < 1e-6 ? 0 : a, volume: q[1] * q[1] * q[2] * S3, edge: 100 * q[1], say: v.t > FLIP ? "hot" : v.t >= 400 ? "near" : "cold" };
    },
    draw: function (v, m, t) {
      var q = quartz(v.t), oxygen = every(q, [q[4], q[5], q[6]], 3), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], dots = [];
      var tint = v.t > FLIP ? ["#F0DCCE", "#DAAA84", "#C37136"] : ["#CFDAF7", "#8EA6EB", "#4A6EE0"], net = [];
      every(q, [q[3], 0, 0], 3).forEach(function (s) {
        if (s[0] * s[0] + s[1] * s[1] < REACH * REACH && s[2] > -0.01 && s[2] < q[2] - 0.01) net.push({ step: Math.round(3 * s[2] / q[2]) % 3, near: around(q, s, oxygen) });
      });
      net.sort(function (a, b) { return a.step - b.step; });
      net.forEach(function (one) {
        var p = one.near.map(function (o) { return [W / 2 + SCALE * o[0], H / 2 - SCALE * o[1]]; }), x = 0, y = 0;
        p.forEach(function (u) { x += u[0] / p.length; y += u[1] / p.length; });
        p.sort(function (u, w) { return Math.atan2(u[1] - y, u[0] - x) - Math.atan2(w[1] - y, w[0] - x); });
        out.push('<polygon points="' + p.map(function (u) { return t.f2(u[0]) + "," + t.f2(u[1]); }).join(" ") + '" fill="' + tint[one.step] + '" stroke="' + LINE + '" stroke-width="1"/>');
        p.forEach(function (u) { dots.push('<circle cx="' + t.f2(u[0]) + '" cy="' + t.f2(u[1]) + '" r="3.4" fill="#BE123C" stroke="#FFFFFF" stroke-width="0.6"/>'); });
      });
      return out.concat(dots).join("");
    },
  };
})());
