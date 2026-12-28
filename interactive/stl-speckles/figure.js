/* P8, chapter 10: a pattern of speckles at the start and a time later, for grains in water at 25 °C. See figure.yaml. */
chbFigure("stl-speckles", (function () {
  var N = 18, M = 60, RATE = 0.00017157251772032003;                                  // RATE is D q² d in 1/s times m, for red light at 90°
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  var spots = (function () {
    var s = 4711, out = [], k;
    function u() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (k = 0; k < M; k++) out.push([18 * u() - 9, 18 * u() - 9, 2 * Math.PI * u(), Math.sqrt(-2 * Math.log(u())) * Math.cos(2 * Math.PI * u())]);
    return out;
  })();
  function decay(v) { return RATE / Math.pow(10, v.p - 9); }
  function pattern(turned, x0, y0, side) {
    var w = side / N, out = "", i, j, k, a, c, s, b;
    for (i = 0; i < N; i++) for (j = 0; j < N; j++) {
      c = s = 0;
      for (k = 0; k < M; k++) {
        a = spots[k][2] + turned * spots[k][3] + 2 * Math.PI * (spots[k][0] * i + spots[k][1] * j) / (4.2 * N);
        c += Math.cos(a);
        s += Math.sin(a);
      }
      b = 1 - Math.exp(-(c * c + s * s) / M / 1.1);
      out += '<rect x="' + f1(x0 + i * w) + '" y="' + f1(y0 + j * w) + '" width="' + f1(w + 0.3) + '" height="' + f1(w + 0.3) + '" fill="rgb(' + Math.round(45 + 210 * b) + "," + Math.round(10 + 200 * Math.pow(b, 2.2)) + "," + Math.round(20 + 170 * Math.pow(b, 2.2)) + ')"/>';
    }
    return out;
  }
  return {
    view: "0 0 460 254",
    model: function (v) {
      var r = decay(v), g = Math.exp(-2 * r * v.t / 1000);
      return { d: Math.pow(10, v.p), half: 500 / r, g: g, say: v.t === 0 ? "start" : g > 0.7 ? "same" : g > 0.1 ? "between" : "new" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="460" height="254"/>' + pattern(0, 16, 30, 198) + pattern(Math.sqrt(2 * decay(v) * v.t / 1000), 246, 30, 198) +
        text(16, 20, vi ? "lúc đầu" : "at the start") + text(246, 20, t.num(v.t, 2) + (vi ? " ms sau" : " ms later")) + text(444, 246, vi ? "mô phỏng" : "simulated", 'text-anchor="end"');
    }
  };
})());
