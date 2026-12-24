/* I2, chapter 8: a cloud of the metal with its signs and the one sum of six ligand clouds that fits it. The reader chooses and turns it.
   See figure.yaml. */
chbFigure("six-clouds-in-groups", (function () {
  var S = chbSpace, W = 440, H = 330, CX = 220, CY = 168, SCALE = 88, R = 1.4, Q = Math.sqrt(0.5), T = Math.sqrt(0.75);
  var AIMS = ["#7C3AED", "#B08AF5", "#EFE8FD"], BETWEEN = ["#0F766E", "#6FB0A9", "#E2F0EE"], PLAIN = ["#475569", "#A3AFBF", "#EEF1F5"], LIGAND = ["#1D4ED8", "#8DA9EF", "#E9EFFD"];
  var X = [[1, 0, 0], [-1, 0, 0]], Y = [[0, 1, 0], [0, -1, 0]], Z = [[0, 0, 1], [0, 0, -1]], SIX = X.concat(Y, Z);
  // name, the size of the function in one direction, the directions of the lobes, the colours, the words
  var CLOUDS = [
    ["s", function () { return 1; }, [], PLAIN, "one"],
    ["p x", function (x) { return x; }, X, PLAIN, "three"], ["p y", function (x, y) { return y; }, Y, PLAIN, "three"], ["p z", function (x, y, z) { return z; }, Z, PLAIN, "three"],
    ["d z²", function (x, y, z) { return (3 * z * z - 1) / 2; }, Z, AIMS, "two"],
    ["d x² − y²", function (x, y) { return T * (x * x - y * y); }, X.concat(Y), AIMS, "two"],
    ["d xy", function (x, y) { return 2 * T * x * y; }, [[Q, Q, 0], [-Q, -Q, 0], [Q, -Q, 0], [-Q, Q, 0]], BETWEEN, "none"],
    ["d xz", function (x, y, z) { return 2 * T * x * z; }, [[Q, 0, Q], [-Q, 0, -Q], [Q, 0, -Q], [-Q, 0, Q]], BETWEEN, "none"],
    ["d yz", function (x, y, z) { return 2 * T * y * z; }, [[0, Q, Q], [0, -Q, -Q], [0, Q, -Q], [0, -Q, Q]], BETWEEN, "none"]];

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
    var u = unit(cross(w, [0.3, 0.5, 0.81])), v = cross(w, u), pts = [[o.cx, o.cy]], way = f.apply(null, w), a, b;
    for (a = 0; a <= 87; a += 3) {
      for (b = 0; b < 360; b += 12) {
        var ca = Math.cos(a * Math.PI / 180), sa = Math.sin(a * Math.PI / 180), cb = Math.cos(b * Math.PI / 180), sb = Math.sin(b * Math.PI / 180);
        var d = w.map(function (q, k) { return ca * q + sa * (cb * u[k] + sb * v[k]); }), g = f.apply(null, d);
        if (g * way <= 0) break;
        var p = put(d.map(function (q) { return q * Math.abs(g); }), o); pts.push([p.x, p.y]);
      }
      if (b < 360) break;
    }
    return hull(pts);
  }
  function weights(k) { return SIX.map(function (p) { return CLOUDS[k][1].apply(null, p); }); }
  function mark(x, y, plus, r) {
    return '<path d="M' + (x - r).toFixed(1) + " " + y.toFixed(1) + "h" + (2 * r).toFixed(1) + (plus ? "M" + x.toFixed(1) + " " + (y - r).toFixed(1) + "v" + (2 * r).toFixed(1) : "") + '" stroke="#111827" stroke-width="2" fill="none"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var w = weights(v.cloud - 1), n = 0, q = 0;
      w.forEach(function (u) { if (Math.abs(u) > 1e-9) n += 1; q += u * u; });
      return { ligands: n, overlap: Math.round(100 * Math.sqrt(q)) / 100, say: CLOUDS[v.cloud - 1][4] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, out = [], c = CLOUDS[v.cloud - 1], hue = c[3], w = weights(v.cloud - 1), seen = [];
      var top = Math.sqrt(w.reduce(function (a, u) { return a + u * u; }, 0));
      ["x", "y", "z"].forEach(function (word, k) {
        [1, -1].forEach(function (s) {
          var p = [0, 0, 0], q = [0, 0, 0]; p[k] = 1.5 * s; q[k] = R;
          var a = put(p, o);
          out.push({ z: -9, svg: '<line x1="' + CX + '" y1="' + CY + '" x2="' + t.f2(a.x) + '" y2="' + t.f2(a.y) + '" stroke="#8A94A3" stroke-width="1"/>' });
          q = put(q, o);
          var far = Math.hypot(q.x - CX, q.y - CY);
          if (far > 1) q = { x: q.x + 26 * (q.x - CX) / far, y: q.y + 26 * (q.y - CY) / far };
          if (s > 0 && far > 34 && !seen.some(function (e) { return Math.abs(e.x - q.x) + Math.abs(e.y - q.y) < 14; })) {
            seen.push(q);
            out.push({ z: 9, svg: '<text class="lab" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 4) + '" text-anchor="middle" font-style="italic">' + word + "</text>" });
          }
        });
      });
      if (!c[2].length) out.push({ z: 0, svg: '<circle cx="' + CX + '" cy="' + CY + '" r="52" fill="' + hue[1] + '" stroke="' + hue[0] + '" stroke-width="1.4"/>' + mark(CX, CY, true, 6) });
      c[2].forEach(function (d) {
        var p = put(d, o), plus = c[1].apply(null, d) > 0, far = Math.hypot(p.x - CX, p.y - CY) > 0.4 * SCALE, s = 0.6 * Math.abs(c[1].apply(null, d));
        out.push({ z: 0.55 * p.z, svg: '<polygon points="' + lobe(c[1], d, o).map(function (q) { return t.f2(q[0]) + "," + t.f2(q[1]); }).join(" ") +
          '" fill="' + hue[plus ? 1 : 2] + '" stroke="' + hue[0] + '" stroke-width="1.4" stroke-linejoin="round"/>' + (far ? mark(CX + s * (p.x - CX), CY + s * (p.y - CY), plus, 5) : "") });
      });
      if (v.cloud === 5) {                                                          // the ring: the half behind, then the half in front
        var phase = Math.atan2(put([0, 1, 0], o).z, put([1, 0, 0], o).z);
        [0, 1].forEach(function (front) {
          function arc(more) {
            for (var k = -30 - more, p = []; k <= 30 + more; k += 1) {
              var f = phase + (front ? 0 : Math.PI) + k * Math.PI / 60, e = put([0.36 * Math.cos(f), 0.36 * Math.sin(f), 0], o);
              p.push(t.f2(e.x) + "," + t.f2(e.y));
            }
            return p.join(" ");
          }
          var g = put([0.36 * Math.cos(phase), 0.36 * Math.sin(phase), 0], o);
          out.push({ z: front ? 0.05 : -0.05, svg: '<polyline points="' + arc(0) + '" fill="none" stroke="' + hue[0] + '" stroke-width="25"/><polyline points="' + arc(1) +
            '" fill="none" stroke="' + hue[2] + '" stroke-width="22"/>' + (front ? mark(g.x, g.y, false, 5) : "") });
        });
      }
      SIX.forEach(function (d, k) {
        var p = put(d.map(function (u) { return R * u; }), o), size = top > 0 ? Math.abs(w[k]) / top : 0, r = 26 * Math.sqrt(size) * p.f;
        if (size < 1e-9) out.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(6 * p.f) + '" fill="#FFFFFF" stroke="' + LIGAND[0] + '" stroke-width="1.4" stroke-dasharray="3 2"/>' });
        else out.push({ z: p.z, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + LIGAND[w[k] > 0 ? 1 : 2] + '" stroke="' + LIGAND[0] + '" stroke-width="1.4"/>' + mark(p.x, p.y, w[k] > 0, 5) });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + '<text class="lab" x="10" y="20">' + c[0] + "</text>";
    },
  };
})());
