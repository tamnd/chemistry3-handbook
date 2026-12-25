/* F6, chapter 13: twelve small rings that hold together weakly, and one chain of thirty-six pieces. The reader warms both. */
chbFigure("warm-the-clump", (function () {
  var BROWN = "#9A5B2A", ORANGE = "#B45309", GREY = "#6B7280";
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  /* The places of the rings in three states: one crowd, four crowds of three, all loose. */
  var COLD = [], WARM = [], LOOSE = [], i, a;
  for (i = 0; i < 12; i++) {
    COLD.push([85 + 34 * (i % 4) + 17 * (Math.floor(i / 4) % 2), 105 + 30 * Math.floor(i / 4)]);
    a = 2 * Math.PI * (i % 3) / 3 + 0.5 * Math.floor(i / 3);
    WARM.push([85 + 104 * (Math.floor(i / 3) % 2), 94 + 96 * Math.floor(i / 6), Math.cos(a), Math.sin(a)]);
    LOOSE.push([40 + 62 * (i % 4) + 14 * (Math.floor(i / 4) % 2), 78 + 58 * Math.floor(i / 4) + 9 * (i % 2 ? 1 : -1)]);
  }
  function between(p, q, u) { return [p[0] + u * (q[0] - p[0]), p[1] + u * (q[1] - p[1])]; }
  function apart(k, r) { return [WARM[k][0] + r * WARM[k][2], WARM[k][1] + r * WARM[k][3]]; }
  function place(k, warm) {
    if (warm < 4) { return COLD[k]; }
    if (warm < 7) { return apart(k, 17 + 2 * (warm - 4)); }
    return between(apart(k, 23), LOOSE[k], 0.85 + (warm - 7) / 20);
  }
  /* The chain: equal steps, and only the direction of the steps depends on the warmth. */
  function chain(warm) {
    var x = 0, y = 0, out = [[0, 0]], k, h, lo = [0, 0], hi = [0, 0];
    for (k = 0; k < 35; k++) {
      h = 0.17 * k + 1.5 * Math.sin(0.31 * k + 0.45 * warm) + 0.5 * Math.sin(0.83 * k - 0.6 * warm);
      x += 11.5 * Math.cos(h); y += 11.5 * Math.sin(h);
      out.push([x, y]);
      lo = [Math.min(lo[0], x), Math.min(lo[1], y)]; hi = [Math.max(hi[0], x), Math.max(hi[1], y)];
    }
    return out.map(function (p) { return [408 + p[0] - (lo[0] + hi[0]) / 2, 146 + p[1] - (lo[1] + hi[1]) / 2]; });
  }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var n = v.warm < 4 ? 1 : v.warm < 7 ? 4 : 12;
      return { clump: n, chain: 1, say: n === 1 ? "cold" : n === 4 ? "warmer" : "loose" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], spots = [], k, j, d, u, p, q, c;
      function text(x, y, words, bold) { out.push('<text class="lab" style="font-size:13px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="middle" x="' + x + '" y="' + y + '">' + words + "</text>"); }
      function line(p, q, more) { out.push('<line x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '" ' + more + "/>"); }
      function bead(p, r) { out.push('<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + r + '" fill="' + BROWN + '" fill-opacity="0.55" stroke-width="0.8" ' + ink("stroke", BROWN) + "/>"); }
      [[8, 258], [274, 258]].forEach(function (f) {
        out.push('<rect x="' + f[0] + '" y="32" width="' + f[1] + '" height="222" rx="5" fill="' + ORANGE + '" fill-opacity="' + (0.02 + 0.02 * v.warm).toFixed(2) + '" stroke-width="1" ' + ink("stroke", GREY) + "/>");
      });
      text(137, 21, vi ? "đám phân tử" : "the clump", true); text(403, 21, vi ? "mạch" : "the chain", true);
      for (k = 0; k < 12; k++) { spots.push(place(k, v.warm)); }
      if (m.clump < 12) {
        for (k = 0; k < 12; k++) {
          for (j = 0; j < k; j++) {
            p = spots[k]; q = spots[j]; d = Math.hypot(p[0] - q[0], p[1] - q[1]);
            if (d < 42 && (m.clump === 1 || Math.floor(k / 3) === Math.floor(j / 3))) { u = 10 / d; line(between(p, q, u), between(p, q, 1 - u), 'stroke-width="1.4" stroke-dasharray="3 3" ' + ink("stroke", GREY)); }
          }
        }
      }
      spots.forEach(function (s, n) {
        var w = [0, 1, 2].map(function (i) { var b = 0.9 * n + 0.35 * v.warm * (n % 2 ? 1 : -1) + 2 * Math.PI * i / 3; return [s[0] + 8.5 * Math.cos(b), s[1] + 8.5 * Math.sin(b)]; });
        line(w[0], w[1], 'stroke-width="2.4" ' + ink("stroke", BROWN)); line(w[1], w[2], 'stroke-width="2.4" ' + ink("stroke", BROWN)); line(w[2], w[0], 'stroke-width="2.4" ' + ink("stroke", BROWN));
        w.forEach(function (b) { bead(b, 3.2); });
      });
      c = chain(v.warm);
      out.push('<path fill="none" stroke-width="2.4" stroke-linejoin="round" ' + ink("stroke", BROWN) + ' d="M' + c.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '"/>');
      c.forEach(function (p) { bead(p, 3.4); });
      text(137, 276, (vi ? "số mảnh: " : "pieces to count: ") + m.clump); text(403, 276, (vi ? "số mảnh: " : "pieces to count: ") + m.chain);
      return out.join("");
    }
  };
})());
