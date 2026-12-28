/* B3, chapter 13: reads of 40 letters fall on a text of 1000 letters. The places come from a small random rule (Park and Miller) with a fixed seed,
   the same as in figs/B3/_b3_13.py. The still twin is figs/B3/b3-13-rain-on-a-line.py. */
chbFigure("rain-on-a-line", (function () {
  var W = 440, H = 300, L = 1000, READ = 40, X = 20, S = 0.4, LINE = 238, seed = 1988, ends = [], ALL = [];
  for (var n = 0; n < 125; n++) {
    seed = seed * 16807 % 2147483647;
    var a = Math.floor(seed / 2147483647 * (L - READ + 1)), k = 0;
    while (k < ends.length && ends[k] > a) k++;
    ends[k] = a + READ + 8;
    ALL.push([a, k]);
  }
  function gaps(n) {
    var met = {}, out = [], p, i;
    for (i = 0; i < n; i++) for (p = ALL[i][0]; p < ALL[i][0] + READ; p++) met[p] = true;
    for (p = 0; p < L; p++) if (!met[p]) {
      if (out.length && out[out.length - 1][1] === p) out[out.length - 1][1] = p + 1; else out.push([p, p + 1]);
    }
    return out;
  }
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = v.reads * READ / L, dry = gaps(v.reads).reduce(function (s, g) { return s + g[1] - g[0]; }, 0);
      return { cover: c, dry: dry, law: L * Math.exp(-c), say: v.reads === 0 ? "dry" : c < 1 ? "first" : c < 3 ? "once" : dry > 0 ? "spots" : "wet" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i;
      function bar(a, b, y, h, ink) { return '<rect x="' + (X + S * a).toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + (S * (b - a)).toFixed(1) + '" height="' + h + '" ' + ink + "/>"; }
      for (i = 0; i < v.reads; i++) out += bar(ALL[i][0], ALL[i][0] + READ, LINE - 14 - 7.6 * ALL[i][1], 5, mix("fill", i === v.reads - 1 ? "#C2410C" : "#7C93E0"));
      out += bar(0, L, LINE, 6, 'fill="#9CA3AF"');
      gaps(v.reads).forEach(function (g) { out += bar(g[0], g[1], LINE - 2, 10, mix("fill", "#BE123C")); });
      [0, 250, 500, 750, 1000].forEach(function (p) { out += '<text class="lab" text-anchor="middle" x="' + (X + S * p) + '" y="264">' + p + "</text>"; });
      return out + '<rect x="20" y="279" width="16" height="9" ' + mix("fill", "#BE123C") + '/><text class="lab" x="42" y="288">' + (vi ? "chưa ai đọc" : "not read yet") +
        '</text><rect x="180" y="279" width="16" height="9" ' + mix("fill", "#C2410C") + '/><text class="lab" x="202" y="288">' + (vi ? "đoạn đọc mới nhất" : "the newest read") + "</text>";
    },
  };
})());
