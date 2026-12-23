/* O1, chapter 12: two radicals that turn, the methyl radical and the triphenylmethyl radical. The number is the part of the middle carbon
   that you can see from where you look, when every atom is as large as the room that it takes. The places are those of the record
   triphenylmethyl-radical, a calculated shape. The still twin is figs/O1/o1-12-crowd-keeps-it-alive.py. */
chbFigure("crowd-keeps-it-alive", (function () {
  var S = chbSpace, W = 420, H = 270, ROOM = { C: 1.7, H: 1.1 }, SCALE = [62, 23], N = 60;
  var M = [
    { name: { en: "methyl radical", vi: "gốc methyl" },
      atoms: [["C", 0, 0, 0], ["H", 0, 1.08, 0], ["H", 0.9353, -0.54, 0], ["H", -0.9353, -0.54, 0]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] },
    { name: { en: "triphenylmethyl radical", vi: "gốc triphenylmethyl" },
      atoms: [["C", 0, 0, 0], ["C", -0.496, 1.418, 0], ["C", 0.076, 2.373, 0.852], ["C", -0.385, 3.692, 0.851], ["C", -1.422, 4.068, 0],
        ["C", -1.999, 3.127, -0.851], ["C", -1.539, 1.809, -0.852], ["C", -0.98, -1.138, 0], ["C", -0.797, -2.237, -0.852],
        ["C", -1.709, -3.295, -0.851], ["C", -2.812, -3.266, 0], ["C", -3.005, -2.179, 0.851], ["C", -2.094, -1.121, 0.852],
        ["C", 1.476, -0.28, 0], ["C", 2.336, 0.428, -0.852], ["C", 3.708, 0.168, -0.851], ["C", 4.234, -0.802, 0],
        ["C", 3.39, -1.512, 0.851], ["C", 2.017, -1.253, 0.852], ["H", 0.883, 2.096, 1.527], ["H", 0.066, 4.423, 1.516],
        ["H", -1.781, 5.094, 0], ["H", -2.808, 3.419, -1.516], ["H", -1.997, 1.089, -1.527], ["H", 0.055, -2.274, -1.527],
        ["H", -1.557, -4.141, -1.516], ["H", -3.521, -4.089, 0], ["H", -3.864, -2.155, 1.516], ["H", -2.257, -0.284, 1.527],
        ["H", 1.942, 1.184, -1.527], ["H", 4.364, 0.722, -1.516], ["H", 5.302, -1.005, 0], ["H", 3.798, -2.269, 1.516],
        ["H", 1.374, -1.813, 1.527]],
      bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 1, 1], [0, 7, 1], [7, 8, 2], [8, 9, 1], [9, 10, 2],
        [10, 11, 1], [11, 12, 2], [12, 7, 1], [0, 13, 1], [13, 14, 2], [14, 15, 1], [15, 16, 2], [16, 17, 1], [17, 18, 2],
        [18, 13, 1], [2, 19, 1], [3, 20, 1], [4, 21, 1], [5, 22, 1], [6, 23, 1], [8, 24, 1], [9, 25, 1], [10, 26, 1], [11, 27, 1],
        [12, 28, 1], [14, 29, 1], [15, 30, 1], [16, 31, 1], [17, 32, 1], [18, 33, 1]] }
  ];
  /* the part of the ball of atom 0 that no other ball hides, on a net of points, in percent of its disc on the page */
  function seen(m, turn, tilt) {
    var o = { turn: turn, tilt: tilt, cx: 0, cy: 0, scale: 1 }, all = 0, free = 0, R = ROOM.C;
    var others = m.atoms.slice(1).map(function (a) { var q = S.place([a[1], a[2], a[3]], o, true); return [q.x, -q.y, q.z, ROOM[a[0]]]; });
    for (var i = 0; i < N; i++) {
      for (var j = 0; j < N; j++) {
        var x = R * (2 * (i + 0.5) / N - 1), y = R * (2 * (j + 0.5) / N - 1), g = R * R - x * x - y * y;
        if (g <= 0) continue;
        all++;
        var z = Math.sqrt(g);
        if (!others.some(function (b) { var d = b[3] * b[3] - (x - b[0]) * (x - b[0]) - (y - b[1]) * (y - b[1]); return d > 0 && b[2] + Math.sqrt(d) > z; })) free++;
      }
    }
    return 100 * free / all;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var free = seen(M[v.show - 1], v.turn, v.tilt);
      return { free: free, say: v.show === 1 ? (free > 70 ? "bare" : "edge") : (free > 20 ? "gap" : "hidden") };
    },
    draw: function (v, m, t) {
      var one = M[v.show - 1];
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        S.paint(S.molecule(one, { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 128, scale: SCALE[v.show - 1] }, t.f2)) +
        '<text class="lab" x="' + W / 2 + '" y="' + (H - 6) + '" text-anchor="middle">' + one.name[t.lang === "vi" ? "vi" : "en"] + "</text>";
    },
  };
})());
