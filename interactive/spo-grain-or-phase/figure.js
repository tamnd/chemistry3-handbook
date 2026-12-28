/* M3, chapter 2: one solid with sixteen grains, coloured by direction or by kind. See figure.yaml. */
chbFigure("spo-grain-or-phase", (function () {
  var W = 440, H = 300, K = 66, X = 18, Y = 34, TALL = 3.9, WIDE = 6.1, LINE = "#374151";
  var SHADES = ["#D7DBE0", "#C3C9D1", "#E6E8EB", "#B3BAC4", "#CDD2D9", "#DEE1E5", "#BBC2CB"];
  var ORDER = [4, 11, 1, 14, 7, 9, 2, 12, 5, 0, 13, 8, 3, 15, 10, 6];       // the grains that change to the second kind, one after the other
  var GRAINS = [
    [[1.962, 2.673], [1.442, 3.301], [0, 2.922], [0, 2.476], [1.302, 1.442], [1.601, 1.491]],
    [[4.456, 1.486], [4.349, 2.349], [4.124, 2.498], [3.379, 2.246], [3.217, 1.612], [3.962, 0.989]],
    [[5.183, 1.429], [5.682, 2.21], [5.329, 2.673], [4.349, 2.349], [4.456, 1.486]],
    [[2.497, 0], [3.954, 0], [3.962, 0.989], [3.217, 1.612], [1.916, 1.278]],
    [[0, 2.476], [0, 0.893], [0.91, 1.014], [1.302, 1.442]],
    [[3.954, 0], [5.969, 0], [5.183, 1.429], [4.456, 1.486], [3.962, 0.989]],
    [[0.75, 0], [2.497, 0], [1.916, 1.278], [1.601, 1.491], [1.302, 1.442], [0.91, 1.014]],
    [[6.1, 2.129], [6.1, 3.9], [5.537, 3.9], [5.39, 3.648], [5.329, 2.673], [5.682, 2.21]],
    [[5.969, 0], [6.1, 0], [6.1, 2.129], [5.682, 2.21], [5.183, 1.429]],
    [[1.444, 3.9], [0, 3.9], [0, 2.922], [1.442, 3.301]],
    [[3.217, 1.612], [3.379, 2.246], [2.708, 3], [1.962, 2.673], [1.601, 1.491], [1.916, 1.278]],
    [[5.39, 3.648], [4.025, 3.307], [4.124, 2.498], [4.349, 2.349], [5.329, 2.673]],
    [[3.299, 3.9], [3.196, 3.9], [2.708, 3], [3.379, 2.246], [4.124, 2.498], [4.025, 3.307]],
    [[0, 0], [0.75, 0], [0.91, 1.014], [0, 0.893]],
    [[5.537, 3.9], [3.299, 3.9], [4.025, 3.307], [5.39, 3.648]],
    [[3.196, 3.9], [1.444, 3.9], [1.442, 3.301], [1.962, 2.673], [2.708, 3]]];

  function area(p) {
    var s = 0, i, q;
    for (i = 0; i < p.length; i++) { q = p[(i + 1) % p.length]; s += p[i][0] * q[1] - q[0] * p[i][1]; }
    return Math.abs(s) / 2;
  }
  function rows(p, angle, gap) {
    var c = Math.cos(angle), s = Math.sin(angle), h = p.map(function (q) { return q[1] * c - q[0] * s; }), out = [], k, i, u, v, hit, q, w;
    for (k = Math.ceil(Math.min.apply(null, h) / gap); k <= Math.max.apply(null, h) / gap; k++) {
      hit = [];
      for (i = 0; i < p.length; i++) {
        q = p[(i + 1) % p.length];
        u = h[i] - k * gap;
        v = h[(i + 1) % p.length] - k * gap;
        if ((u <= 0) !== (v <= 0)) { w = u / (u - v); hit.push([p[i][0] + w * (q[0] - p[i][0]), p[i][1] + w * (q[1] - p[i][1])]); }
      }
      if (hit.length === 2) out.push(hit);
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var part = 0, all = 0;
      GRAINS.forEach(function (p, i) { all += area(p); if (ORDER.indexOf(i) < v.second) part += area(p); });
      return { grains: 16, phases: v.second > 0 && v.second < 16 ? 2 : 1, share: 100 * part / all, say: v.colour < 1.5 ? "direction" : v.second > 0 && v.second < 16 ? "two" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], kind = v.colour >= 1.5;
      function px(q) { return t.f2(X + K * q[0]) + " " + t.f2(Y + K * (TALL - q[1])); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      GRAINS.forEach(function (p, i) {
        var fill = kind ? (ORDER.indexOf(i) < v.second ? "#F5B971" : "#D7DBE0") : SHADES[i % 7];
        out.push('<path d="M' + p.map(px).join("L") + 'Z" fill="' + fill + '" stroke="' + LINE + '" stroke-width="1.6" stroke-linejoin="round"/>');
        if (!kind) out.push('<path d="' + rows(p, (37 * i % 180) * Math.PI / 180, 0.17).map(function (h) { return "M" + px(h[0]) + "L" + px(h[1]); }).join("") + '" fill="none" stroke="#6B7280" stroke-width="0.8"/>');
      });
      out.push('<rect x="' + X + '" y="' + Y + '" width="' + t.f2(K * WIDE) + '" height="' + t.f2(K * TALL) + '" fill="none" stroke="' + LINE + '" stroke-width="2"/>');
      out.push('<text class="lab" x="' + (X + K * WIDE / 2) + '" y="22" text-anchor="middle">' + (kind ? (vi ? "mỗi loại chất một màu: đếm pha" : "each kind its own colour: count phases") : (vi ? "mỗi hướng một sắc xám: đếm hạt" : "each direction its own shade: count grains")) + "</text>");
      return out.join("");
    },
  };
})());
