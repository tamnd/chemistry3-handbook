/* S13, chapter 7: looks at hydrogen in its lowest state, one by one; see figure.yaml. Each look is a new atom. The distance is
   the sum of three waiting lengths, which has the density r^2 exp(-2 r) of the 1s cloud, and all directions are equal. */
chbFigure("dot-by-dot", (function () {
  var W = 400, H = 236, MOST = 3000, A0 = 0.0529177210544, BLUE = "#1D4ED8", CX = 200, CY = 112, S = 460, NEAR = 0.1, runs = {};

  function chance(seed) {
    return function () {
      seed = (seed + 0x6D2B79F5) | 0;
      var t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function run(k) {
    if (runs[k]) return runs[k];
    var u = chance(100 * k + 7), out = [], r, z, a, s;
    while (out.length < MOST) {
      r = -A0 / 2 * Math.log((1 - u()) * (1 - u()) * (1 - u()));
      z = 2 * u() - 1;
      a = 2 * Math.PI * u();
      s = r * Math.sqrt(1 - z * z);
      out.push([s * Math.cos(a), r * z, r]);
    }
    return (runs[k] = out);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = run(v.run), i, near = 0;
      for (i = 0; i < v.n; i++) if (d[i][2] < NEAR) near++;
      return { near: near, share: 100 * near / v.n,
        say: v.n < 30 ? "few" : v.n < 600 ? "maybe" : v.run === 1 ? "cloud" : "again" };
    },
    draw: function (v, m, t) {
      var d = run(v.run), p = [], out = [], i, x, y, vi = t.lang === "vi";
      var blue = 'style="stroke:color-mix(in srgb, ' + BLUE + ' 78%, var(--ink, #1a1a1a))"';
      for (i = 0; i < v.n; i++) {
        x = CX + S * d[i][0];
        y = CY - S * d[i][1];
        if (x > 4 && x < W - 4 && y > 4 && y < H - 4) p.push("M" + t.f2(x) + " " + t.f2(y) + "h.01");
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<path fill="none" stroke="' + BLUE + '" ' + blue + ' stroke-linecap="round" stroke-width="' +
        (v.n < 30 ? 5 : v.n < 600 ? 3.2 : 1.9) + '" d="' + p.join("") + '"/>');
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="3" fill="#BE123C" stroke="#fff" stroke-width="0.8"/>');
      out.push('<line class="line" x1="' + (W - 12 - 0.1 * S) + '" y1="220" x2="' + (W - 12) + '" y2="220"/>');
      out.push('<text class="num" x="' + (W - 12 - 0.05 * S) + '" y="214" text-anchor="middle">' + (vi ? "0,1 nm" : "0.1 nm") + "</text>");
      return out.join("");
    },
  };
})());
