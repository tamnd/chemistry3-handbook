/* P1, chapter 6: electrons that land one by one behind one slit or two slits; see figure.yaml. The numbers by chance come
   from a small generator with a fixed start, so that the same slider gives the same picture. */
chbFigure("one-dot-at-a-time", (function () {
  var W = 400, H = 236, MOST = 4000, EDGE = 2.5, BLUE = "#1D4ED8", X0 = 20, X1 = 380, runs = {};

  function chance(seed) {
    return function () {
      seed = (seed + 0x6D2B79F5) | 0;
      var t = Math.imul(seed ^ (seed >>> 15), 1 | seed);
      t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  // the density on the screen: u is the extra way from slit to slit, in wavelengths; slits 50 nm wide and 280 nm apart
  function density(u, slits) {
    var a = Math.PI * u * 50 / 280, one = Math.abs(a) < 1e-9 ? 1 : Math.pow(Math.sin(a) / a, 2);
    return slits === 2 ? one * Math.pow(Math.cos(Math.PI * u), 2) : one;
  }
  function run(slits) {
    if (runs[slits]) return runs[slits];
    var r = chance(6), out = [], u;
    while (out.length < MOST) {
      u = -EDGE + 2 * EDGE * r();
      if (r() < density(u, slits)) out.push([u, (r() + r() + r()) / 3]);
    }
    return (runs[slits] = out);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = run(v.slits), i, bright = 0;
      for (i = 0; i < v.n; i++) if (Math.abs(d[i][0] - Math.round(d[i][0])) < 0.25) bright++;
      return { bright: bright, dark: v.n - bright,
        say: v.slits === 1 ? (v.n < 300 ? "few" : "one") : v.n < 40 ? "few" : v.n < 400 ? "maybe" : "two" };
    },
    draw: function (v, m, t) {
      var d = run(v.slits), out = [], p = [], bars = [], i, k, N = 50, most = 0, s = (X1 - X0) / (2 * EDGE), vi = t.lang === "vi";
      var blue = 'style="stroke:color-mix(in srgb, ' + BLUE + ' 78%, var(--ink, #1a1a1a))"';
      for (i = 0; i < N; i++) bars.push(0);
      for (i = 0; i < v.n; i++) {
        p.push("M" + t.f2(X0 + s * (d[i][0] + EDGE)) + " " + t.f2(10 + 120 * d[i][1]) + "h.01");
        k = Math.min(N - 1, Math.floor((d[i][0] + EDGE) / (2 * EDGE) * N));
        bars[k]++;
      }
      bars.forEach(function (b) { most = Math.max(most, b); });
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect fill="none" stroke="currentColor" stroke-opacity="0.4" x="' + X0 + '" y="8" width="' + (X1 - X0) + '" height="124"/>');
      out.push('<path fill="none" stroke="' + BLUE + '" ' + blue + ' stroke-linecap="round" stroke-width="' + (v.n < 300 ? 3.2 : 1.8) + '" d="' + p.join("") + '"/>');
      if (v.n >= 40) bars.forEach(function (b, j) {
        var h = 62 * b / most, w = (X1 - X0) / N;
        out.push('<rect fill="' + BLUE + '" fill-opacity="0.45" x="' + t.f2(X0 + j * w) + '" y="' + t.f2(212 - h) + '" width="' + t.f2(w - 0.6) + '" height="' + t.f2(h) + '"/>');
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="212" x2="' + X1 + '" y2="212"/>');
      out.push('<text class="lab" x="200" y="230" text-anchor="middle">' + (vi ? "số chấm trong từng dải hẹp của màn" : "dots in each narrow strip of the screen") + "</text>");
      return out.join("");
    },
  };
})());
