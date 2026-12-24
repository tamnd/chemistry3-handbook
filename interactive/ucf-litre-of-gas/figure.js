/* T1, chapter 2: the room of one mole of a gas at a temperature and a pressure; see figure.yaml. */
chbFigure("ucf-litre-of-gas", (function () {
  var W = 420, H = 270, K = 50, R = 0.08314462618, X = 40, Y = 238, BLUE = "#1F6FB8", GAS = "#1D4ED8";
  /* Twelve places in a cube of the edge 1: right, up, back. */
  var AT = [[0.14, 0.2, 0.3], [0.45, 0.12, 0.7], [0.8, 0.16, 0.2], [0.24, 0.5, 0.8], [0.58, 0.42, 0.35], [0.88, 0.5, 0.75], [0.12, 0.78, 0.2], [0.42, 0.72, 0.55],
    [0.7, 0.8, 0.15], [0.3, 0.9, 0.85], [0.86, 0.86, 0.6], [0.62, 0.14, 0.9]];

  function cube(x, y, s, fill, t) {
    var d = 0.32 * s;
    function poly(p, o) { return '<polygon class="axis" points="' + p.map(function (q) { return t.f2(q[0]) + "," + t.f2(q[1]); }).join(" ") + '" style="fill:' + fill + ";fill-opacity:" + o + ';stroke-width:1.2"/>'; }
    return poly([[x, y], [x + s, y], [x + s, y - s], [x, y - s]], 0.12) + poly([[x, y - s], [x + d, y - s - d], [x + s + d, y - s - d], [x + s, y - s]], 0.2)
      + poly([[x + s, y], [x + s + d, y - d], [x + s + d, y - s - d], [x + s, y - s]], 0.28);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var vm = R * (v.celsius + 273.15) / v.p;
      return { vm: vm, air: 100000 / vm * 28.97 / 1000, say: v.p > 1 ? "pressed" : v.celsius < 15 ? "cold" : v.celsius > 40 ? "hot" : "room" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = K * Math.cbrt(m.vm), d = 0.32 * s, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += cube(X, Y, s, BLUE, t);
      AT.forEach(function (p) {
        var x = X + (0.06 + 0.88 * p[0]) * s + p[2] * d * 0.8, y = Y - (0.06 + 0.86 * p[1]) * s - p[2] * d * 0.8;
        out += '<circle cx="' + t.f2(x - 2.6) + '" cy="' + t.f2(y) + '" r="3.4" fill="' + GAS + '"/><circle cx="' + t.f2(x + 2.6) + '" cy="' + t.f2(y) + '" r="3.4" fill="' + GAS + '"/>';
      });
      out += cube(322, Y, K, "#9CA3AF", t);
      out += '<text class="num" x="355" y="' + (Y + 18) + '" text-anchor="middle">' + (vi ? "1 lít" : "1 litre") + "</text>";
      out += '<text class="num" x="' + X + '" y="' + (Y + 18) + '">' + (vi ? "một mol khí; phân tử vẽ quá to" : "one mole of gas; molecules far too large") + "</text>";
      return out;
    },
  };
})());
