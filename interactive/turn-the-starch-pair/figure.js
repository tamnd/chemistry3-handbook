/* E3, chapter 2: two strands of starch round each other, one ball for each unit of glucose; see figure.yaml. */
chbFigure("turn-the-starch-pair", (function () {
  var S = chbSpace, W = 420, H = 300, PITCH = 2.1, PER = 6, RADIUS = 0.36, FINE = 5, INK = ["#B45309", "#7C3A06"], EDGE = ["#7C2D12", "#431407"];
  function spot(strand, k, n) {
    var a = 2 * Math.PI * k / PER + strand * Math.PI;
    return [PITCH * (k - (n - 1) / 2) / PER, RADIUS * Math.cos(a), -RADIUS * Math.sin(a)];
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = Math.round(v.n);
      return { "long": PITCH * n / PER, turns: n / PER, say: n < 9 ? "short" : "more" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 46 }, n = Math.round(v.n), parts = [], s, k, p, q;
      for (s = 0; s < 2; s++) {
        for (k = 0; k < (n - 1) * FINE; k++) {
          p = S.place(spot(s, k / FINE, n), o, true);
          q = S.place(spot(s, (k + 1) / FINE, n), o, true);
          parts.push({ z: (p.z + q.z) / 2 - 0.02, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + INK[s] + '" stroke-width="5" stroke-linecap="round"' +
            (p.z + q.z < 0 ? ' opacity="0.7"' : "") + "/>" });
        }
        for (k = 0; k < n; k++) {
          p = S.place(spot(s, k, n), o, true);
          parts.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(8.5 + 2 * p.z) + '" fill="' + INK[s] + '" stroke="' + EDGE[s] + '" stroke-width="1.2"/>' });
        }
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
