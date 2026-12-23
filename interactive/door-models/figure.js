/* O1, chapter 8: five bromides from behind, each atom as large as the room that it takes. The places are those of the records in structures/, calculated
   shapes, with the carbon atom of the bromine at the origin and the bromine straight behind it. The program finds for each point of a grid which ball is in
   front, and draws the edge between two balls where the two are equally far in front. */
chbFigure("door-models", (function () {
  var S = chbSpace, W = 420, H = 270, SCALE = 27, STEP = 0.1;
  var RADIUS = { H: 1.10, C: 1.70, Br: 1.85 };                   // van der Waals radii, angstroms
  var PAINT = { H: "#FFFFFF", C: "#9CA3AF", Br: "#A45A2A" }, GREEN = "#34B3A0";
  var DOORS = [null,
    { atoms: [["C", 0, 0, 0], ["Br", 0, 0, -1.934], ["H", 0, 1.037, 0.339], ["H", 0.899, -0.518, 0.339], ["H", -0.898, -0.518, 0.339]],
      green: 0, next: null, moving: [] },
    { atoms: [["C", 0, 1.421, 0.514], ["C", 0, 0, 0], ["Br", 0, 0, -1.945], ["H", 0, 1.449, 1.609], ["H", -0.891, 1.95, 0.163], ["H", 0.88, 1.971, 0.165], ["H", -0.893, -0.544, 0.317], ["H", 0.893, -0.544, 0.317]],
      green: 1, next: 0, moving: [3, 4, 5] },
    { atoms: [["C", 1.212, 2.194, 0.009], ["C", 0, 1.428, 0.514], ["C", 0, 0, 0], ["Br", 0, 0, -1.947], ["H", 2.141, 1.723, 0.344], ["H", 1.196, 3.221, 0.389], ["H", 1.222, 2.236, -1.084], ["H", 0, 1.438, 1.611], ["H", -0.912, 1.948, 0.194], ["H", 0.893, -0.548, 0.312], ["H", -0.893, -0.548, 0.312]],
      green: 2, next: 1, moving: [0, 4, 5, 6, 7, 8] },
    { atoms: [["C", -1.271, 2.15, 0.107], ["C", 0, 1.424, 0.555], ["C", 1.227, 2.218, 0.097], ["C", 0, 0, 0], ["Br", 0, 0, -1.95], ["H", -1.329, 2.215, -0.984], ["H", -2.165, 1.625, 0.463], ["H", -1.301, 3.168, 0.51], ["H", 0, 1.394, 1.652], ["H", 2.157, 1.77, 0.462], ["H", 1.283, 2.269, -0.995], ["H", 1.188, 3.244, 0.48], ["H", 0.907, -0.544, 0.285], ["H", -0.875, -0.575, 0.318]],
      green: 3, next: 1, moving: [0, 2, 5, 6, 7, 8, 9, 10, 11] },
    { atoms: [["C", 0, 1.339, 2.169], ["C", 0, 1.404, 0.632], ["C", -1.193, 2.247, 0.151], ["C", 1.297, 2.112, 0.184], ["C", 0, 0, 0], ["Br", 0, 0, -1.948], ["H", 0.121, 2.337, 2.605], ["H", 0.822, 0.715, 2.538], ["H", -0.936, 0.93, 2.563], ["H", -1.237, 2.282, -0.944], ["H", -1.116, 3.279, 0.511], ["H", -2.149, 1.852, 0.513], ["H", 1.362, 3.124, 0.6], ["H", 1.343, 2.198, -0.907], ["H", 2.183, 1.559, 0.514], ["H", -0.888, -0.571, 0.292], ["H", 0.888, -0.571, 0.292]],
      green: 4, next: 1, moving: [0, 2, 3, 6, 7, 8, 9, 10, 11, 12, 13, 14] }];

  // The atoms after a turn of the chain about its first bond and a view from (turn, tilt), in degrees: [symbol, x, y, z].
  function places(v) {
    var d = DOORS[v.pick], out = d.atoms.map(function (a) { return a.slice(1); });
    if (d.next !== null) {
      var u = out[d.next], n = Math.hypot(u[0], u[1], u[2]), k = u.map(function (x) { return x / n; }), t = v.chain * Math.PI / 180;
      d.moving.forEach(function (i) {
        var p = out[i], dot = p[0] * k[0] + p[1] * k[1] + p[2] * k[2];
        var c = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
        out[i] = p.map(function (x, j) { return x * Math.cos(t) + c[j] * Math.sin(t) + k[j] * dot * (1 - Math.cos(t)); });
      });
    }
    return out.map(function (p, i) { return [d.atoms[i][0]].concat(S.view(p, v.turn, v.tilt)); });
  }

  // The part of the disc of the green atom that is in front of all others, on a grid of 160 by 160 points.
  function share(v) {
    var at = places(v), g = DOORS[v.pick].green, r = RADIUS.C, all = 0, seen = 0;
    for (var i = 0; i < 160; i++) {
      for (var j = 0; j < 160; j++) {
        var dx = r * ((i + 0.5) / 80 - 1), dy = r * ((j + 0.5) / 80 - 1), rest = r * r - dx * dx - dy * dy;
        if (rest <= 0) continue;
        var x = at[g][1] + dx, y = at[g][2] + dy, z = at[g][3] + Math.sqrt(rest);
        all++;
        if (at.every(function (a, n) {
          var q = RADIUS[a[0]], d = q * q - (a[1] - x) * (a[1] - x) - (a[2] - y) * (a[2] - y);
          return n === g || d <= 0 || a[3] + Math.sqrt(d) < z;
        })) seen++;
      }
    }
    return 100 * seen / all;
  }

  // The visible part of each ball: a path to fill and a path for its edge.
  function balls(v, t, cx, cy) {
    var at = places(v), n = at.length, lo = [99, 99], hi = [-99, -99];
    at.forEach(function (a) {
      for (var k = 0; k < 2; k++) {
        lo[k] = Math.min(lo[k], a[k + 1] - RADIUS[a[0]] - 0.1);
        hi[k] = Math.max(hi[k], a[k + 1] + RADIUS[a[0]] + 0.1);
      }
    });
    var nx = Math.ceil((hi[0] - lo[0]) / STEP) + 1, ny = Math.ceil((hi[1] - lo[1]) / STEP) + 1, field = [], i, j, k;
    for (k = 0; k < n; k++) field.push(new Float64Array(nx * ny));
    for (j = 0; j < ny; j++) {
      for (i = 0; i < nx; i++) {
        var x = lo[0] + i * STEP, y = lo[1] + j * STEP, z = [], rim = [];
        for (k = 0; k < n; k++) {
          var r = RADIUS[at[k][0]], d = r * r - (at[k][1] - x) * (at[k][1] - x) - (at[k][2] - y) * (at[k][2] - y);
          rim.push(r - Math.sqrt(r * r - d));
          z.push(d > 0 ? at[k][3] + Math.sqrt(d) : at[k][3]);
        }
        for (k = 0; k < n; k++) {               // how far inside the visible part: the distance to the own rim or to that of a ball in front
          var best = rim[k];
          for (var o = 0; best > -0.3 && o < n; o++) {
            if (o === k || rim[k] <= 0) continue;
            if (rim[o] > 0) best = Math.min(best, Math.max(z[k] - z[o], -rim[o]));
            else if (z[o] > z[k]) best = Math.min(best, -rim[o]);
          }
          field[k][j * nx + i] = best;
        }
      }
    }
    function P(u, w) { return t.f2(cx + SCALE * (lo[0] + u * STEP)) + " " + t.f2(cy - SCALE * (lo[1] + w * STEP)); }
    return at.map(function (a, m) {
      var f = field[m], fill = "", edge = "", run = -1;
      for (var q = 0; q < ny - 1; q++) {
        for (var p = 0; p < nx; p++) {
          var c = p < nx - 1 ? [f[q * nx + p], f[q * nx + p + 1], f[(q + 1) * nx + p + 1], f[(q + 1) * nx + p]] : [-1, -1, -1, -1];
          var plus = c.filter(function (s) { return s > 0; }).length;
          if (plus === 4) { if (run < 0) run = p; continue; }
          if (run >= 0) { fill += "M" + P(run, q) + "L" + P(p, q) + "L" + P(p, q + 1) + "L" + P(run, q + 1) + "Z"; run = -1; }
          if (plus === 0) continue;
          var C = [[p, q], [p + 1, q], [p + 1, q + 1], [p, q + 1]], ring = [], cuts = [];
          for (var s = 0; s < 4; s++) {
            var e = (s + 1) % 4;
            if (c[s] > 0) ring.push(P(C[s][0], C[s][1]));
            if ((c[s] > 0) !== (c[e] > 0)) {
              var w = c[s] / (c[s] - c[e]), g = P(C[s][0] + w * (C[e][0] - C[s][0]), C[s][1] + w * (C[e][1] - C[s][1]));
              ring.push(g);
              cuts.push(g);
            }
          }
          fill += "M" + ring.join("L") + "Z";
          for (var b = 0; b + 1 < cuts.length; b += 2) edge += "M" + cuts[b] + "L" + cuts[b + 1];
        }
      }
      if (!fill) return "";
      var colour = m === DOORS[v.pick].green ? GREEN : PAINT[a[0]];
      return '<path d="' + fill + '" fill="' + colour + '" stroke="' + colour + '" stroke-width="0.7"/>' +
        '<path d="' + edge + '" fill="none" stroke="#1F2328" stroke-width="1.1" stroke-linecap="round"/>';
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { open: share(v), say: "s" + v.pick };
    },
    draw: function (v, m, t) {
      var parts = balls(v, t, W / 2, H / 2 + 24);
      var both = parts.map(function (s) { var k = s.indexOf('<path d="', 5); return [s.slice(0, k), s.slice(k)]; });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + both.map(function (s) { return s[0]; }).join("") +
        both.map(function (s) { return s[1]; }).join("");
    },
  };
})());
