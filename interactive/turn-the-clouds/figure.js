/* I2, chapter 4: one of the five d orbitals between six charges, four in a square or four on corners of a cube. The reader chooses and turns it.
   See figure.yaml. */
chbFigure("turn-the-clouds", (function () {
  var S = chbSpace, W = 440, H = 330, CX = 220, CY = 168, SCALE = 92, R = 1.32, Q = Math.sqrt(0.5), C = 1 / Math.sqrt(3);
  var AIMS = ["#7C3AED", "#CBB2F8"], BETWEEN = ["#0F766E", "#9CC5C1"], CHARGE = ["#1D4ED8", "#C3D1F6"];
  // name, the size of the function in one direction, the directions of the lobes
  var CLOUDS = [
    ["z²", function (x, y, z) { return (3 * z * z - 1) / 2; }, [[0, 0, 1], [0, 0, -1]]],
    ["x² − y²", function (x, y) { return x * x - y * y; }, [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]]],
    ["xy", function (x, y) { return 2 * x * y; }, [[Q, Q, 0], [-Q, -Q, 0], [Q, -Q, 0], [-Q, Q, 0]]],
    ["xz", function (x, y, z) { return 2 * x * z; }, [[Q, 0, Q], [-Q, 0, -Q], [Q, 0, -Q], [-Q, 0, Q]]],
    ["yz", function (x, y, z) { return 2 * y * z; }, [[0, Q, Q], [0, -Q, -Q], [0, Q, -Q], [0, -Q, Q]]]];
  var SQUARE = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0]];
  var CHARGES = [SQUARE.concat([[0, 0, 1], [0, 0, -1]]), SQUARE, [[C, C, C], [C, -C, -C], [-C, C, -C], [-C, -C, C]]];

  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { var n = Math.sqrt(dot(a, a)); return a.map(function (u) { return u / n; }); }
  function put(p, o) { return S.place([p[1], p[2], p[0]], o); }                    // x to the reader, y to the right, z up
  function hull(p) {
    function half(row) {
      var out = [];
      row.forEach(function (q) {
        while (out.length > 1) {
          var a = out[out.length - 2], b = out[out.length - 1];
          if ((b[0] - a[0]) * (q[1] - a[1]) > (b[1] - a[1]) * (q[0] - a[0])) break;
          out.pop();
        }
        out.push(q);
      });
      return out.slice(0, -1);
    }
    p = p.slice().sort(function (a, b) { return a[0] - b[0] || a[1] - b[1]; });
    return half(p).concat(half(p.slice().reverse()));
  }
  function lobe(f, w, o) {
    var u = unit(cross(w, [0.3, 0.5, 0.81])), v = cross(w, u), pts = [[o.cx, o.cy]], sign = f.apply(null, w), a, b;
    for (a = 0; a <= 54; a += 3) {
      for (b = 0; b < 360; b += 12) {
        var ca = Math.cos(a * Math.PI / 180), sa = Math.sin(a * Math.PI / 180), cb = Math.cos(b * Math.PI / 180), sb = Math.sin(b * Math.PI / 180);
        var d = w.map(function (q, k) { return ca * q + sa * (cb * u[k] + sb * v[k]); }), g = f.apply(null, d);
        if (g * sign > 0) { var p = put(d.map(function (q) { return q * Math.abs(g); }), o); pts.push([p.x, p.y]); }
      }
    }
    return hull(pts);
  }
  function nearest(v) {
    var top = 0;
    CLOUDS[v.cloud - 1][2].forEach(function (w) { CHARGES[v.charges - 1].forEach(function (q) { top = Math.max(top, dot(w, q)); }); });
    return Math.acos(Math.min(1, top)) * 180 / Math.PI;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = 0, a = nearest(v);
      CLOUDS[v.cloud - 1][2].forEach(function (w) { if (CHARGES[v.charges - 1].some(function (q) { return dot(w, q) > 0.999; })) n += 1; });
      return { hits: n, angle: Math.round(100 * a) / 100, say: a < 1 ? "at" : a < 40 ? "nearer" : a < 50 ? "between" : a < 60 ? "wider" : "away" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, out = [], c = CLOUDS[v.cloud - 1];
      var hue = v.cloud < 3 ? AIMS : BETWEEN, seen = [];
      if (v.charges === 3) hue = v.cloud < 3 ? BETWEEN : AIMS;                      // four corners turn the order over
      ["x", "y", "z"].forEach(function (word, k) {
        [1, -1].forEach(function (s) {
          var p = [0, 0, 0]; p[k] = 1.5 * s;
          var a = put(p, o), q = [0, 0, 0]; q[k] = 1.62;
          out.push({ z: -9, svg: '<line x1="' + CX + '" y1="' + CY + '" x2="' + t.f2(a.x) + '" y2="' + t.f2(a.y) + '" stroke="#8A94A3" stroke-width="1"/>' });
          q = put(q, o);
          if (s > 0 && Math.abs(q.x - CX) + Math.abs(q.y - CY) > 30 && !seen.some(function (e) { return Math.abs(e.x - q.x) + Math.abs(e.y - q.y) < 14; })) {
            seen.push(q);
            out.push({ z: 9, svg: '<text class="lab" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 4) + '" text-anchor="middle" font-style="italic">' + word + "</text>" });
          }
        });
      });
      c[2].forEach(function (w) {
        out.push({ z: 0.55 * put(w, o).z, svg: '<polygon points="' + lobe(c[1], w, o).map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" ") +
          '" fill="' + hue[1] + '" stroke="' + hue[0] + '" stroke-width="1.4" stroke-linejoin="round"/>' });
      });
      if (v.cloud === 1) {                                                          // the ring: the half behind, then the half in front
        var phase = Math.atan2(put([0, 1, 0], o).z, put([1, 0, 0], o).z);
        [0, 1].forEach(function (front) {
          function arc(more) {
            for (var k = -30 - more, p = []; k <= 30 + more; k += 1) {
              var f = phase + (front ? 0 : Math.PI) + k * Math.PI / 60, e = put([0.36 * Math.cos(f), 0.36 * Math.sin(f), 0], o);
              p.push(t.f2(e.x) + "," + t.f2(e.y));
            }
            return p.join(" ");
          }
          out.push({ z: front ? 0.05 : -0.05, svg: '<polyline points="' + arc(0) + '" fill="none" stroke="' + hue[0] + '" stroke-width="25"/><polyline points="' + arc(1) +
            '" fill="none" stroke="' + hue[1] + '" stroke-width="22"/>' });
        });
      }
      CHARGES[v.charges - 1].forEach(function (q) {
        var p = put(q.map(function (u) { return R * u; }), o), r = 13 * p.f;
        out.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + CHARGE[1] + '" stroke="' + CHARGE[0] + '" stroke-width="1.4"/>' +
          '<line x1="' + t.f2(p.x - 0.5 * r) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(p.x + 0.5 * r) + '" y2="' + t.f2(p.y) + '" stroke="' + CHARGE[0] + '" stroke-width="2.4"/>' });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + '<text class="lab" x="10" y="20">d ' + c[0] + "</text>";
    },
  };
})());
