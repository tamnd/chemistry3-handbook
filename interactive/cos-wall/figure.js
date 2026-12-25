/* T1, chapter 12: a small tank, one k times as wide and high, and the small ones that fill it; see figure.yaml. */
chbFigure("cos-wall", (function () {
  var W = 460, H = 262, UNIT = 25, GAP = 0.3, TILT = 22 * Math.PI / 180, BLUE = "#465B73";
  var FACES = [[1, 0, 0, "#A7B1BE"], [-1, 0, 0, "#A7B1BE"], [0, 1, 0, "#E3E7EB"], [0, -1, 0, "#BCC4CE"], [0, 0, 1, "#C9D0D8"], [0, 0, -1, "#C9D0D8"]];
  function seen(p, a) {
    var x = p[0] * Math.cos(a) + p[2] * Math.sin(a), z = -p[0] * Math.sin(a) + p[2] * Math.cos(a);
    return [x, p[1] * Math.cos(TILT) - z * Math.sin(TILT), z * Math.cos(TILT) + p[1] * Math.sin(TILT)];
  }
  function text(x, y, s) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  /* A tank with its middle at `mid` (in small tanks), drawn round the point (cx, cy) of the page, with the seams of its sheets. */
  function box(cx, cy, mid, side, a) {
    var out = "";
    FACES.forEach(function (f) {
      if (seen(f, a)[2] <= 0.001) return;
      var u = [f[1], f[2], f[0]], w = [f[2], f[0], f[1]];
      function spot(s, t) {
        var q = [0, 1, 2].map(function (k) { return mid[k] + side * (f[k] / 2 + s * u[k] + t * w[k]); }), p = seen(q, a);
        return (cx + UNIT * p[0]).toFixed(1) + " " + (cy - UNIT * p[1]).toFixed(1);
      }
      out += '<path d="M' + spot(-0.5, -0.5) + "L" + spot(0.5, -0.5) + "L" + spot(0.5, 0.5) + "L" + spot(-0.5, 0.5) + 'Z" fill="' + f[3] + '" stroke="' + BLUE + '" stroke-width="1.1" stroke-linejoin="round"/>';
      var d = "";
      for (var k = 1; k < side; k++) d += "M" + spot(k / side - 0.5, -0.5) + "L" + spot(k / side - 0.5, 0.5) + "M" + spot(-0.5, k / side - 0.5) + "L" + spot(0.5, k / side - 0.5);
      if (d) out += '<path d="' + d + '" fill="none" stroke="' + BLUE + '" stroke-width="0.7"/>';
    });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.size;
      return { count: n * n * n, large: 6 * n * n, small: 6 * n * n * n, say: n === 1 ? "one" : n === 2 ? "two" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = v.turn * Math.PI / 180, n = v.size, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', list = [], i, j, k;
      function sheets(c) { return vi ? c + " tấm" : c + " sheets"; }
      out += box(42, 116, [0, 0, 0], 1, a) + box(155, 116, [0, 0, 0], n, a);
      for (i = 0; i < n; i++) for (j = 0; j < n; j++) for (k = 0; k < n; k++) list.push([i, j, k].map(function (q) { return (1 + GAP) * (q - (n - 1) / 2); }));
      list.sort(function (p, q) { return seen(p, a)[2] - seen(q, a)[2]; });
      list.forEach(function (p) { out += box(345, 116, p, 1, a); });
      out += text(42, 232, vi ? "bồn nhỏ" : "small") + text(42, 251, sheets(6));
      out += text(155, 232, vi ? "bồn lớn" : "large") + text(155, 251, sheets(m.large));
      return out + text(345, 232, m.count + (vi ? " bồn nhỏ" : m.count === 1 ? " small one" : " small ones")) + text(345, 251, sheets(m.small));
    },
  };
})());
