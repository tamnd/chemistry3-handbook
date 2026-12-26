/* P5, chapter 6: the dances of water and of carbon dioxide, to turn. See figure.yaml. Places and ways of the atoms are in pm. */
chbFigure("dances-of-water-and-co2", (function () {
  var S = chbSpace, W = 420, H = 280;
  var WATER = [["O", 0.00, 30.00, 0.00], ["H", -75.75, -28.65, 0.00], ["H", 75.75, -28.65, 0.00]], CARBON = [["O", -116.2, 0, 0], ["C", 0, 0, 0], ["O", 116.2, 0, 0]];
  var DANCES = [
    { say: "w1", place: 3657, times: 10, ways: [[0, 0.36644501303, 0], [-3.65379775375, -2.90787414575, 0], [3.65379775375, -2.90787414575, 0]] },
    { say: "w2", place: 1595, times: 10, ways: [[0, -0.65709804789, 0], [-4.67275996329, 5.21431144301, 0], [4.67275996329, 5.21431144301, 0]] },
    { say: "w3", place: 3756, times: 10, ways: [[0.452700537672, 0, 0], [-3.59234303225, -2.78148916235, 0], [-3.59234303225, 2.78148916235, 0]] },
    { say: "c1", place: 1337, times: 30, ways: [[-1.98547267433, 0, 0], [0, 0, 0], [1.98547267433, 0, 0]] },
    { say: "c2", place: 667, times: 15, ways: [[0, -1.46761862049, 0], [0, 3.91240575491, 0], [0, -1.46761862049, 0]] },
    { say: "c2b", place: 667, times: 15, ways: [[0, 0, -1.46761862049], [0, 0, 3.91240575491], [0, 0, -1.46761862049]] },
    { say: "c3", place: 2349, times: 30, ways: [[0.782351835559, 0, 0], [-2.08560846876, 0, 0], [0.782351835559, 0, 0]] }
  ];
  function molecule(d, part) {
    var water = d.say.charAt(0) === "w", rest = water ? WATER : CARBON;
    return { atoms: rest.map(function (a, i) { return [a[0]].concat(d.ways[i].map(function (w, k) { return (a[k + 1] + d.times * part * w) / 100; })); }), bonds: water ? [[0, 1, 1], [0, 2, 1]] : [[0, 1, 2], [1, 2, 2]] };
  }
  // One scale and one centre for the whole swing, so that every ball stays inside and the picture does not jump.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var d = DANCES[Math.round(v.dance) - 1];
      return { place: d.place, way: Math.max.apply(null, d.ways.map(function (w) { return Math.hypot(w[0], w[1], w[2]); })), times: d.times, say: d.say };
    },
    draw: function (v, m, t) {
      var d = DANCES[Math.round(v.dance) - 1], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 82 };
      fit(molecule(d, 1).atoms.concat(molecule(d, -1).atoms, molecule(d, 0).atoms).map(function (a) { return a.slice(1).concat(0.4); }), o, [4, W - 4, 4, H - 4]);
      var parts = S.molecule(molecule(d, v.swing / 100), o, t.f2);
      o.ghost = true;
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(molecule(d, 0), o, t.f2)) + S.paint(parts);
    }
  };
})());
