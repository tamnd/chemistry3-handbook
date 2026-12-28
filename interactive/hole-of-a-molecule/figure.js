/* Q2, chapter 8: ethanol in its hole, turned by a slider. The dots stand on the wall that is left of nine balls. See figure.yaml.
   The still twin is figs/Q2/q2-08-hole-of-a-molecule.py. */
chbFigure("hole-of-a-molecule", (function () {
  var W = 440, H = 300, CX = 220, CY = 150, K = 0.42, TILT = 15 * Math.PI / 180;
  var S = "CCOHHHHHH", R = { H: 120, O: 152, C: 185 }, INK = { H: "#6B7280", O: "#BE123C", C: "#1F2937" };
  var P = [[-94.4, 40.0, 0.0], [32.0, -43.3, 0.0], [144.5, 43.3, 0.0], [-97.6, 105.1, -88.0], [-183.2, -23.8, 0.0], [-97.6, 105.1, 88.0], [36.3, -106.6, 89.1], [36.3, -106.6, -89.1], [223.8, -13.0, 0.0]];
  var BONDS = [[0, 1], [1, 2], [0, 3], [0, 4], [0, 5], [1, 6], [1, 7], [2, 8]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function seen(turn) {
    var a = turn * Math.PI / 180, ca = Math.cos(a), sa = Math.sin(a), cb = Math.cos(TILT), sb = Math.sin(TILT);
    return P.map(function (p) {
      var x = p[0] * ca + p[2] * sa, z = p[2] * ca - p[0] * sa;
      return [x, p[1] * cb - z * sb, p[1] * sb + z * cb, R[S[P.indexOf(p)]]];
    });
  }
  function ends(q, k) {
    var lo = Math.min.apply(null, q.map(function (p) { return p[k] - p[3]; })), hi = Math.max.apply(null, q.map(function (p) { return p[k] + p[3]; }));
    return [lo, hi];
  }
  function hidden(q, i, x, y, z) {
    return q.some(function (p, j) {
      var d = p[3] * p[3] - (p[0] - x) * (p[0] - x) - (p[1] - y) * (p[1] - y);
      return j !== i && d > 0 && p[2] + Math.sqrt(d) > z;
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = seen(v.turn), x = ends(q, 0), y = ends(q, 1), z = q[S.indexOf("O")][2];
      return { wide: x[1] - x[0], high: y[1] - y[0], say: z > 40 ? "front" : z < -40 ? "back" : "side" };
    },
    draw: function (v, m, t) {
      var q = seen(v.turn), ex = ends(q, 0), ey = ends(q, 1), mx = (ex[0] + ex[1]) / 2, my = (ey[0] + ey[1]) / 2, N = 160, i, n;
      function X(x) { return (CX + K * (x - mx)).toFixed(1); }
      function Y(y) { return (CY - K * (y - my)).toFixed(1); }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', '<rect fill="#3B82F6" fill-opacity="0.25" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      q.forEach(function (p) { out.push('<circle class="bg" cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="' + (K * p[3]).toFixed(1) + '"/>'); });
      BONDS.forEach(function (b) {
        out.push('<line stroke="currentColor" stroke-opacity="0.35" stroke-width="3" x1="' + X(q[b[0]][0]) + '" y1="' + Y(q[b[0]][1]) + '" x2="' + X(q[b[1]][0]) + '" y2="' + Y(q[b[1]][1]) + '"/>');
      });
      q.forEach(function (p, j) {
        out.push("<circle " + ink("fill", INK[S[j]]) + ' fill-opacity="0.45" cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="' + (S[j] === "H" ? 5 : 8) + '"/>');
      });
      q.forEach(function (p, j) {
        var dots = "";
        for (i = 0; i < N; i++) {
          var c = 1 - 2 * (i + 0.5) / N, s = Math.sqrt(1 - c * c), f = Math.PI * (1 + Math.sqrt(5)) * (i + 0.5);
          if (c <= 0) continue;
          n = [p[0] + p[3] * s * Math.cos(f), p[1] + p[3] * s * Math.sin(f), p[2] + p[3] * c];
          if (!hidden(q, j, n[0], n[1], n[2])) dots += "M" + X(n[0]) + " " + Y(n[1]) + "h0";
        }
        if (dots) out.push("<path " + ink("stroke", INK[S[j]]) + ' stroke-width="2.6" stroke-linecap="round" d="' + dots + '"/>');
      });
      return out.join("");
    },
  };
})());
