/* M2, chapter 10: an oxygen atom lands on wüstite, takes two electrons, and an iron ion walks out to it.
   The still twin is figs/M2/m2-10-air.py. */
chbFigure("oxygen-builds-a-layer", (function () {
  var W = 440, H = 350, S = 48, X = 52, Y = 262, WARM = "#C2410C", COOL = "#1E6091", THREE = "#86198F", GREY = "#6B7280";
  var NEW = [3, 4], GONE = [4, 2], GIVE = [[1, 3], [6, 2]];
  function at(i, j) { return [X + S * i, Y - S * j]; }
  function ball(p, kind, ring) {
    var r = { fe: 0.36, three: 0.33, ox: 0.56, atom: 0.42, empty: 0.36 }[kind] * S, ink = { fe: WARM, three: THREE, ox: COOL, atom: GREY, empty: WARM }[kind];
    var q = 'cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" ', word = { fe: "2+", three: "3+", ox: "2\u2212", atom: "O" }[kind];
    if (kind === "empty") return "<circle " + q + 'r="' + r.toFixed(1) + '" style="fill:var(--bg, #fff);stroke:' + ink + '" stroke-width="2" stroke-dasharray="4 3"/>';
    return "<circle " + q + 'r="' + r.toFixed(1) + '" style="fill:color-mix(in srgb, ' + ink + (kind === "ox" || kind === "atom" ? " 20%" : " 45%") + ", var(--bg, #fff));stroke:" + ink + '" stroke-width="1.4"/>' +
      (ring ? "<circle " + q + 'r="' + (r + 2.5).toFixed(1) + '" fill="none" style="stroke:var(--ink, #1a1a1a)" stroke-width="2.4"/>' : "") +
      '<text class="lab" text-anchor="middle" x="' + p[0].toFixed(1) + '" y="' + (p[1] + 5).toFixed(1) + '">' + word + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.step;
      return { three: Math.min(n, 2), empty: n >= 3 ? 1 : 0, charge: 0, say: ["land", "first", "second", "leaves", "sits", "count"][n] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.step, big = "", small = "", over = "", i, j, k, p, q, kind;
      for (j = 0; j < 4; j++) for (i = 0; i < 8; i++) {
        kind = (i + j) % 2 === 0 ? "fe" : "ox";
        for (k = 0; k < 2; k++) if (GIVE[k][0] === i && GIVE[k][1] === j && n > k) kind = "three";
        if (i === GONE[0] && j === GONE[1] && n >= 3) kind = "empty";
        if (kind === "ox") big += ball(at(i, j), kind, false); else small += ball(at(i, j), kind, n > 0 && n < 3 && kind === "three");
      }
      p = at(NEW[0], NEW[1]);
      if (n === 0) over += ball([p[0], p[1] - 14], "atom", true);
      else if (n === 1) over += ball(p, "atom", true) + '<text class="lab" text-anchor="start" x="' + (p[0] + 32) + '" y="' + (p[1] + 5) + '">' + (vi ? "có một electron" : "has one electron") + "</text>";
      else over += ball(p, "ox", n === 2);
      q = at(NEW[0] + 1, NEW[1]);
      p = at(GONE[0], GONE[1]);
      if (n === 3) over += ball([p[0] + 0.5 * S, (p[1] + q[1]) / 2], "fe", true);
      if (n > 3) over += ball(q, "fe", n === 4);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + big + small + over +
        (n === 5 ? '<text class="lab" x="24" y="314">' + (vi ? "16 sắt, 17 oxygen" : "16 iron, 17 oxygen") + "</text>" : "") +
        '<text class="lab" text-anchor="end" x="428" y="338">' + (vi ? "một lớp của một tinh thể lí tưởng" : "one layer of an ideal crystal") + "</text>";
    },
  };
})());
