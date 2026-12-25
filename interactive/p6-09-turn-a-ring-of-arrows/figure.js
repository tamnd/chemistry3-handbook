/* P6, chapter 9: a sheet of flat ice of 16 points. A ring of arrows is turned, one arrow after the other; see figure.yaml. An arrow points
   from the molecule that has the hydrogen atom to the other one. right[r][c] = 1: to the right; down[r][c] = 1: down. The edges are joined. */
chbFigure("p6-09-turn-a-ring-of-arrows", (function () {
  var W = 440, H = 440, A = 88, X0 = 88, Y0 = 88, BLUE = "#1D4ED8", BROWN = "#B45309", RED = "#B91C1C";
  var RIGHT = [[0, 1, 1, 1], [1, 1, 1, 0], [0, 0, 0, 0], [1, 0, 0, 1]], DOWN = [[1, 0, 1, 0], [0, 0, 1, 1], [0, 0, 1, 1], [0, 1, 1, 0]];
  var RINGS = [
    [["d", 0, 1], ["r", 0, 0], ["d", 0, 0], ["r", 1, 0]],
    [["r", 2, 1], ["r", 2, 0], ["d", 1, 0], ["r", 1, 0], ["r", 1, 1], ["d", 1, 2]],
    [["r", 2, 2], ["r", 2, 1], ["d", 1, 1], ["d", 0, 1], ["r", 0, 1], ["d", 0, 2], ["r", 1, 2], ["d", 1, 3]],
    [["r", 3, 2], ["r", 3, 1], ["d", 2, 1], ["d", 1, 1], ["d", 0, 1], ["r", 0, 1], ["d", 0, 2], ["r", 1, 2], ["d", 1, 3], ["d", 2, 3]]
  ];
  function copy(m) { return m.map(function (r) { return r.slice(); }); }
  function state(v) {
    var s = { r: copy(RIGHT), d: copy(DOWN) }, ring = RINGS[v.ring - 1], n = Math.min(v.step, ring.length);
    ring.slice(0, n).forEach(function (l) { s[l[0]][l[1]][l[2]] = 1 - s[l[0]][l[1]][l[2]]; });
    s.n = n;
    s.len = ring.length;
    return s;
  }
  function out(s, i, j) { return s.r[i][j] + s.d[i][j] + (1 - s.r[i][(j + 3) % 4]) + (1 - s.d[(i + 3) % 4][j]); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v), bad = 0, i, j;
      for (i = 0; i < 4; i++) for (j = 0; j < 4; j++) if (out(s, i, j) !== 2) bad += 1;
      return { turned: s.n, length: s.len, wrong: bad, say: s.n === 0 ? "start" : s.n < s.len ? "way" : "done" };
    },
    draw: function (v, m, t) {
      var s = state(v), ring = RINGS[v.ring - 1], svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j;
      function arrow(x1, y1, x2, y2, fwd, colour, width) {      /* a line with its head in the middle */
        var a = fwd ? [x1, y1, x2, y2] : [x2, y2, x1, y1], long = Math.hypot(a[2] - a[0], a[3] - a[1]), u = (a[2] - a[0]) / long, w = (a[3] - a[1]) / long;
        var mx = (a[0] + a[2]) / 2, my = (a[1] + a[3]) / 2, h = 6 + 1.2 * width;
        svg += '<line x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(a[2]) + '" y2="' + t.f2(a[3]) + '" stroke="' + colour + '" stroke-width="' + width + '"/>';
        svg += '<polygon points="' + t.f2(mx + h * u) + "," + t.f2(my + h * w) + " " + t.f2(mx - 0.7 * h * u - 0.8 * h * w) + "," + t.f2(my - 0.7 * h * w + 0.8 * h * u) + " " +
          t.f2(mx - 0.7 * h * u + 0.8 * h * w) + "," + t.f2(my - 0.7 * h * w - 0.8 * h * u) + '" fill="' + colour + '"/>';
      }
      function hot(k, i, j) { return ring.some(function (l) { return l[0] === k && l[1] === i && l[2] === j; }); }
      for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
          var x = X0 + A * j, y = Y0 + A * i, on = hot("r", i, j), dn = hot("d", i, j), stub = 0.68 * A;
          arrow(x, y, x + (j < 3 ? A : stub), y, s.r[i][j], on ? BROWN : BLUE, on ? 5 : 2);
          arrow(x, y, x, y + (i < 3 ? A : stub), s.d[i][j], dn ? BROWN : BLUE, dn ? 5 : 2);
          if (j === 3) arrow(X0 - stub, y, X0, y, s.r[i][3], BLUE, 2);
          if (i === 3) arrow(x, Y0 - stub, x, Y0, s.d[3][j], BLUE, 2);
        }
      }
      for (i = 0; i < 4; i++) {
        for (j = 0; j < 4; j++) {
          var n = out(s, i, j);
          svg += '<circle cx="' + (X0 + A * j) + '" cy="' + (Y0 + A * i) + '" r="' + (n === 2 ? 6 : 15) + '" fill="' + (n === 2 ? "#1C1F26" : "#FFFFFF") + '" stroke="' + (n === 2 ? "#1C1F26" : RED) + '" stroke-width="' + (n === 2 ? 1 : 3) + '"/>';
          if (n !== 2) svg += '<text x="' + (X0 + A * j) + '" y="' + (Y0 + A * i + 6) + '" text-anchor="middle" font-size="18" fill="' + RED + '">' + n + "</text>";
        }
      }
      return svg;
    }
  };
})());
