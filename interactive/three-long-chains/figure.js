/* P6, chapter 12: three ideal chains of 1000 links in space, to turn; see figure.yaml. */
chbFigure("three-long-chains", (function () {
  var S = chbSpace, W = 440, H = 270, N = 1000, SCALE = 3.1, SEEDS = [1, 8, 2], COLOURS = ["#1D4ED8", "#B45309", "#0F6868"];
  // the same numbers as in figs/P6/_p6_12.py: x -> 48271 x mod (2^31 - 1)
  function chances(seed) {
    var s = 7919 * seed, i;
    function next() { s = s * 48271 % 2147483647; return s / 2147483647; }
    for (i = 0; i < 10; i++) next();
    return next;
  }
  var CHAINS = SEEDS.map(function (seed) {
    var next = chances(seed), p = [0, 0, 0], m = [0, 0, 0], pts = [p], i, c, a, s;
    for (i = 0; i < N; i++) {
      c = 2 * next() - 1;
      a = 2 * Math.PI * next();
      s = Math.sqrt(1 - c * c);
      p = [p[0] + s * Math.cos(a), p[1] + s * Math.sin(a), p[2] + c];
      pts.push(p);
    }
    pts.forEach(function (q) { m = [m[0] + q[0] / (N + 1), m[1] + q[1] / (N + 1), m[2] + q[2] / (N + 1)]; });
    return pts.map(function (q) { return [q[0] - m[0], q[1] - m[1], q[2] - m[2]]; });
  });
  function ends(chain) { return Math.hypot(chain[N][0] - chain[0][0], chain[N][1] - chain[0][1], chain[N][2] - chain[0][2]); }
  function seen(chain, v) {                                    // the distance of the ends as it looks on the page
    var p = S.view(chain[0], v.turn, v.tilt), q = S.view(chain[N], v.turn, v.tilt);
    return Math.hypot(q[0] - p[0], q[1] - p[1]);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = seen(CHAINS[0], v);
      return { seen: d, real: ends(CHAINS[0]), say: d < 8 ? "hidden" : d > 19 ? "flat" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', bar = SCALE * Math.sqrt(N);
      CHAINS.forEach(function (chain, i) {
        var o = { turn: v.turn, tilt: v.tilt, cx: 73.5 + 146.5 * i, cy: 92, scale: SCALE }, d = "", q;
        chain.forEach(function (p, j) { q = S.place(p, o, true); d += (j ? "L" : "M") + t.f2(q.x) + " " + t.f2(q.y); });
        out += '<path d="' + d + '" fill="none" stroke="' + COLOURS[i] + '" stroke-width="0.9" stroke-linejoin="round"/>';
        [chain[0], chain[N]].forEach(function (p) {
          q = S.place(p, o, true);
          out += '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="6" fill="none" stroke="currentColor" stroke-width="2.4"/>';
        });
        out += '<text class="lab" x="' + t.f2(o.cx) + '" y="196" text-anchor="middle">' + (vi ? "hai đầu cách nhau" : "ends apart by") + "</text>";
        out += '<text class="lab" x="' + t.f2(o.cx) + '" y="213" text-anchor="middle">' + Math.round(ends(chain)) + (vi ? " mắt xích" : " links") + "</text>";
      });
      out += '<line x1="20" y1="244" x2="' + t.f2(20 + bar) + '" y2="244" stroke="currentColor" stroke-width="3"/>';
      return out + '<text class="lab" x="' + t.f2(32 + bar) + '" y="248">' + (vi ? "căn bậc hai của 1000: 32 mắt xích" : "the root of 1000: 32 links") + "</text>";
    }
  };
})());
