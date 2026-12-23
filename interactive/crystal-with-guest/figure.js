/* A1, chapter 9: a block of 5 by 5 by 5 ions of silver chloride with a bromide ion in its middle, to turn, and to open layer by layer. The balls have the sizes of the still
   picture figs/A1/a1-09-crystal-with-guest.py: chloride almost touches chloride's silver neighbours, and the distance of two neighbours is one unit. */
chbFigure("crystal-with-guest", (function () {
  var S = chbSpace, W = 420, H = 262, N = 5, MIDDLE = 2, BALL = { Cl: [0.49, "#1D4ED8", "#A9BEF3"], Ag: [0.37, "#B45309", "#E5BF9C"], Br: [0.54, "#86198F", "#D9A6DE"] };

  function kind(i, j, k) { return i === MIDDLE && j === MIDDLE && k === MIDDLE ? "Br" : (i + j + k) % 2 === 0 ? "Cl" : "Ag"; }
  function layers(v) { return N - v.gone; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = { Cl: 0, Ag: 0, Br: 0 }, i, j, k, out = S.view([0, 0, 1], v.turn, v.tilt)[2];
      for (k = 0; k < layers(v); k++) for (j = 0; j < N; j++) for (i = 0; i < N; i++) n[kind(i, j, k)]++;
      return { cl: n.Cl, ag: n.Ag, say: v.gone < 2 ? "hidden" : out > 0.25 ? "open" : "behind" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 31 }, pieces = [], i, j, k;
      for (k = 0; k < layers(v); k++) {
        for (j = 0; j < N; j++) {
          for (i = 0; i < N; i++) {
            var b = BALL[kind(i, j, k)], q = S.place([i - 2, j - 2, k - 2], o), r = o.scale * q.f * b[0];
            pieces.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(r) + '" fill="' + b[1] + '" stroke="#FFFFFF" stroke-width="0.6"/><circle cx="' + t.f2(q.x - 0.28 * r) +
              '" cy="' + t.f2(q.y - 0.3 * r) + '" r="' + t.f2(0.33 * r) + '" fill="' + b[2] + '"/>' });
          }
        }
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
