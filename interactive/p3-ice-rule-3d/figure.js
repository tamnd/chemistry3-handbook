/* P3, chapter 5: a piece of ice of 27 oxygen atoms. Each has two near hydrogen atoms and two far ones, in twelve patterns. */
chbFigure("p3-ice-rule-3d", (function () {
  var S = chbSpace, W = 440, H = 400, BOND = 0.96 / 2.76;
  var ATOMS = [
    [0.0, 0.0, 0.0, 0], [-2.253, -1.301, -0.908, 2], [0.0, 2.602, -0.908, 2], [2.253, -1.301, -0.908, 2], [0.0, 0.0, 2.765, 3],
    [-2.253, -1.301, -3.673, 1], [-2.253, -1.301, 3.673, 1], [0.0, 2.602, -3.673, 1], [0.0, 2.602, 3.673, 1], [2.253, -1.301, -3.673, 1],
    [2.253, -1.301, 3.673, 1], [-4.506, 0.0, 0.0, 0], [-2.253, -3.902, 0.0, 0], [-2.253, 3.902, 0.0, 0], [2.253, -3.902, 0.0, 0],
    [2.253, 3.902, 0.0, 0], [4.506, 0.0, 0.0, 0], [0.0, 0.0, -4.581, 3], [-4.506, 2.602, -0.908, 2], [0.0, -5.203, -0.908, 2],
    [4.506, 2.602, -0.908, 2], [-4.506, 0.0, 2.765, 3], [-2.253, -3.902, 2.765, 3], [-2.253, 3.902, 2.765, 3], [2.253, -3.902, 2.765, 3],
    [2.253, 3.902, 2.765, 3], [4.506, 0.0, 2.765, 3]
  ];
  var LINES = [
    [[0.0, 0.0, 2.765], [-2.253, -1.301, -0.908], [0.0, 2.602, -0.908], [2.253, -1.301, -0.908]],
    [[0.0, 0.0, 2.765], [-2.253, 1.301, -0.908], [0.0, -2.602, -0.908], [2.253, 1.301, -0.908]],
    [[-2.253, 1.301, 0.908], [0.0, -2.602, 0.908], [2.253, 1.301, 0.908], [0.0, 0.0, -2.765]],
    [[-2.253, -1.301, 0.908], [0.0, 2.602, 0.908], [2.253, -1.301, 0.908], [0.0, 0.0, -2.765]]
  ];
  var PAIRS = [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]];
  /* found by a search with a fixed seed: on each line between two atoms there is one hydrogen */
  var PATTERNS = [
    "040115115122033425403115443", "321223325431111130111011132", "511322105031314524104151241",
    "132001340044004000420410403", "404540450543045411215204423", "253434524555344503224554553",
    "345045242204450143340545332", "020015305050110344320013155", "233500004442055120310004433",
    "551355521014302114412523101", "115200132533521231555553132", "404340240040252020330304303"
  ];
  function mine(v, i) { return PAIRS[+PATTERNS[v.pattern - 1].charAt(i)]; }
  function add(p, d, f) { return [p[0] + f * d[0], p[1] + f * d[1], p[2] + f * d[2]]; }
  function apart(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function where(p, v) {                                     /* the long axis of the crystal is upright */
    return S.place([p[0], p[2], -p[1]], { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 30 });
  }
  function count(v, far) {                                   /* the hydrogen atoms on the four lines of the blue atom */
    var n = 0;
    LINES[ATOMS[0][3]].forEach(function (d, k) {
      var here = mine(v, 0).indexOf(k) >= 0, there = false;
      ATOMS.forEach(function (b, j) {
        if (j === 0 || apart(add(ATOMS[0], d, 1), b) > 0.05) return;
        mine(v, j).forEach(function (m) { if (apart(add(b, LINES[b[3]][m], 1), ATOMS[0]) < 0.05) there = true; });
      });
      if (far ? there : here) n += 1;
    });
    return n;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { near: count(v, false), far: count(v, true), way: +PATTERNS[v.pattern - 1].charAt(0) + 1, say: v.pattern < 2 ? "first" : v.pattern < 7 ? "other" : "again" };
    },
    draw: function (v, m, t) {
      var pieces = [];
      function stick(p, q, z, colour, width) {
        pieces.push({ z: z, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) +
          '" stroke="' + colour + '" stroke-width="' + width + '"/>' });
      }
      function ball(p, r, colour, z) {
        pieces.push({ z: z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + r + '" fill="' + colour +
          '" stroke="#1C1F26" stroke-width="1.2"/>' });
      }
      ATOMS.forEach(function (a, i) {
        var p = where(a, v);
        ball(p, i === 0 ? 13 : 10, i === 0 ? "#1D4ED8" : "#E25C5C", p.z);
        LINES[a[3]].forEach(function (d, k) {
          var b = add(a, d, 1), q = where(b, v);
          ATOMS.forEach(function (o, j) { if (j > i && apart(o, b) < 0.05) stick(p, q, (p.z + q.z) / 2 - 0.4, "#8A8F98", 1.5); });
          if (mine(v, i).indexOf(k) < 0) return;
          var h = where(add(a, d, BOND), v);
          var long = Math.hypot(h.x - p.x, h.y - p.y), r = i === 0 ? 13 : 10;
          if (long > r) stick({ x: p.x + (h.x - p.x) * r / long, y: p.y + (h.y - p.y) * r / long }, h, h.z - 0.05, "#5B616B", 4);
          ball(h, 6, i === 0 ? "#FDE68A" : "#FFFFFF", h.z + 0.05);
        });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    }
  };
})());
