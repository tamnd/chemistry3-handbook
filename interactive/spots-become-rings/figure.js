/* M2, chapter 5: the beams of one, ten or many crystals of salt on a flat screen. See figure.yaml. */
chbFigure("spots-become-rings", (function () {
  var W = 440, H = 260, R = 154.06, A = 564.01, SLACK = 1.2, S = 72, MARK = "#0F6868", seen = {};
  var KIND = [[1, 1, 1], [2, 0, 0], [2, 2, 0], [3, 1, 1], [2, 2, 2]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function family(q) {
    var out = {}, i, j, k, a, s = [1, -1];
    [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]].forEach(function (p) {
      for (i = 0; i < 2; i++) for (j = 0; j < 2; j++) for (k = 0; k < 2; k++) {
        a = [s[i] * q[p[0]] || 0, s[j] * q[p[1]] || 0, s[k] * q[p[2]] || 0];
        out[a.join()] = a;
      }
    });
    return Object.keys(out).sort().map(function (n) { return out[n]; });
  }
  var ALL = KIND.map(family);
  function spots(n) {
    if (seen[n]) return seen[n];
    var run = 1953, out = [], c, i, a, b, d = 2 * Math.PI, q, x, y, z, w;
    function next() { run = run * 16807 % 2147483647; return run / 2147483647; }
    for (c = 0; c < n; c++) {
      var s = [next(), next(), next()];
      a = Math.sqrt(1 - s[0]); b = Math.sqrt(s[0]);
      x = a * Math.sin(d * s[1]); y = a * Math.cos(d * s[1]); z = b * Math.sin(d * s[2]); w = b * Math.cos(d * s[2]);
      var m = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)], [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]];
      for (i = 0; i < KIND.length; i++) {
        q = Math.sqrt(KIND[i][0] * KIND[i][0] + KIND[i][1] * KIND[i][1] + KIND[i][2] * KIND[i][2]);
        var t = Math.asin(R * q / (2 * A));
        ALL[i].forEach(function (p) {
          var u = m.map(function (r) { return (r[0] * p[0] + r[1] * p[1] + r[2] * p[2]) / q; });
          var off = (Math.asin(Math.max(-1, Math.min(1, -u[2]))) - t) * 180 / Math.PI, r = Math.hypot(u[0], u[1]);
          if (Math.abs(off) < SLACK) out.push([Math.tan(2 * t) * u[0] / r, Math.tan(2 * t) * u[1] / r, i]);
        });
      }
    }
    return (seen[n] = out);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var rings = {};
      spots(v.n).forEach(function (p) { rings[p[2]] = 1; });
      var k = Object.keys(rings).length;
      return { spots: spots(v.n).length, rings: k, say: k < 5 ? "few" : "full" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], cx = 220, cy = 130;
      out.push('<rect x="' + (cx - 122) + '" y="' + (cy - 122) + '" width="244" height="244" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1"/>');
      out.push('<circle cx="' + cx + '" cy="' + cy + '" r="5" style="fill:var(--ink, #1a1a1a)"/>');
      spots(v.n).forEach(function (p) {
        out.push('<circle cx="' + (cx + S * p[0]).toFixed(1) + '" cy="' + (cy - S * p[1]).toFixed(1) + '" r="' + (v.n < 40 ? 2.6 : 1.5) + '" style="stroke:none;' + ink("fill", MARK) + '"/>');
      });
      return out.join("");
    }
  };
})());
