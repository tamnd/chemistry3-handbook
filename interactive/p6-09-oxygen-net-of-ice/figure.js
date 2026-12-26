/* P6, chapter 9: a piece of ice with only its 27 oxygen atoms; see figure.yaml. Two atoms are neighbours at 2.76 angstroms. */
chbFigure("p6-09-oxygen-net-of-ice", (function () {
  var S = chbSpace, W = 440, H = 400, BLUE = "#1D4ED8", BROWN = "#B45309", GREY = "#8A8F98", RED = "#E25C5C";
  var ATOMS = [
    [0.0, 0.0, 0.0], [-2.253, -1.301, -0.908], [0.0, 2.602, -0.908], [2.253, -1.301, -0.908], [0.0, 0.0, 2.765],
    [-2.253, -1.301, -3.673], [-2.253, -1.301, 3.673], [0.0, 2.602, -3.673], [0.0, 2.602, 3.673], [2.253, -1.301, -3.673],
    [2.253, -1.301, 3.673], [-4.506, 0.0, 0.0], [-2.253, -3.902, 0.0], [-2.253, 3.902, 0.0], [2.253, -3.902, 0.0],
    [2.253, 3.902, 0.0], [4.506, 0.0, 0.0], [0.0, 0.0, -4.581], [-4.506, 2.602, -0.908], [0.0, -5.203, -0.908],
    [4.506, 2.602, -0.908], [-4.506, 0.0, 2.765], [-2.253, -3.902, 2.765], [-2.253, 3.902, 2.765], [2.253, -3.902, 2.765],
    [2.253, 3.902, 2.765], [4.506, 0.0, 2.765]
  ];
  var NEAR = ATOMS.map(function (a, i) {
    return ATOMS.map(function (b, j) { return j; }).filter(function (j) {
      var b = ATOMS[j];
      return j !== i && Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]) < 2.9;
    });
  });
  var RINGS = [];                                              /* the rings of six lines through the blue atom, each one once */
  (function walk(path) {
    NEAR[path[path.length - 1]].forEach(function (j) {
      if (j === 0 && path.length === 6 && path[1] < path[5]) RINGS.push(path);
      if (path.length < 6 && path.indexOf(j) < 0) walk(path.concat([j]));
    });
  })([0]);
  function marked(v) {                                         /* the lines to draw thick */
    if (v.show === 1) return [];
    if (v.show === 2) return NEAR[0].map(function (j) { return [0, j]; });
    var ring = RINGS[v.show - 3];
    return ring.map(function (i, k) { return [i, ring[(k + 1) % 6]]; });
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { near: NEAR[0].length, rings: RINGS.length, lines: marked(v).length, say: v.show === 1 ? "net" : v.show === 2 ? "four" : "ring" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 30 }, thick = marked(v), pieces = [];
      var at = ATOMS.map(function (p) { return S.place([p[0], p[2], -p[1]], o); });      /* the long axis is upright */
      function hot(i, j) { return thick.some(function (l) { return l[0] === i && l[1] === j || l[0] === j && l[1] === i; }); }
      at.forEach(function (p, i) {
        NEAR[i].forEach(function (j) {
          if (j < i) return;
          var on = hot(i, j), q = at[j];
          pieces.push({ z: (p.z + q.z) / 2 - 0.4, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' +
            t.f2(q.y) + '" stroke="' + (on ? BROWN : GREY) + '" stroke-width="' + (on ? 5 : 1.5) + '"/>' });
        });
        var in_it = thick.some(function (l) { return l.indexOf(i) >= 0; });
        pieces.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + (i === 0 ? 12 : in_it ? 10 : 8) + '" fill="' +
          (i === 0 ? BLUE : RED) + '" stroke="#1C1F26" stroke-width="1.2"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    }
  };
})());
