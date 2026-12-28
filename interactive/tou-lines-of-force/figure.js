/* M3, chapter 4: lines of force round an oval hole in a wide plate that is pulled up and down. The exact solution with a conformal map; see figure.yaml. */
chbFigure("tou-lines-of-force", (function () {
  var W = 440, H = 320, X = 150, Y = 160, A = 40, HALF = 130, UP = 130, N = 16, PULL = "#1D4ED8", CRACK = "#B91C1C", STEEL = "#4B5563";
  function mul(p, q) { return [p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]]; }
  function div(p, q) { var d = q[0] * q[0] + q[1] * q[1]; return [(p[0] * q[0] + p[1] * q[1]) / d, (p[1] * q[0] - p[0] * q[1]) / d]; }
  function root(p) { var r = Math.hypot(p[0], p[1]), u = Math.sqrt((r + p[0]) / 2), v = Math.sqrt(Math.max(0, (r - p[0]) / 2)); return [u, p[1] < 0 ? -v : v]; }
  /* the force between the middle line and the point (x, y), for the stress 1 far away */
  function carried(x, y, a, b) {
    var size = (a + b) / 2, m = (a - b) / (a + b), w = [x / size, y / size], d, t, s, f, df, g, q;
    d = mul(w, w); d = root([d[0] - 4 * m, d[1]]);
    t = [(w[0] + d[0]) / 2, (w[1] + d[1]) / 2]; s = [(w[0] - d[0]) / 2, (w[1] - d[1]) / 2];
    if (Math.hypot(t[0], t[1]) < Math.hypot(s[0], s[1])) t = s;
    q = div([1, 0], t); s = mul(t, t);
    f = [size / 4 * (t[0] - (2 + m) * q[0])];
    d = div([1, 0], s);
    df = div([(1 + (2 + m) * d[0]) / 4, (2 + m) * d[1] / 4], [1 - m * d[0], -m * d[1]]);
    g = div(t, [s[0] - m, s[1]]);
    g = -size / 2 * (-t[0] - q[0] / m + (1 + m * m) * (1 + m) / m * g[0]);
    return f[0] + x * df[0] + y * df[1] + g;
  }
  function place(k, y, a, b) {
    var lo = Math.abs(y) < b ? a * Math.sqrt(1 - y * y / b / b) : 0, hi = 400, mid, i;
    for (i = 0; i < 26; i++) { mid = (lo + hi) / 2; if (carried(mid, y, a, b) < k) lo = mid; else hi = mid; }
    return (lo + hi) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.height / 100, f = 1 + 2 / h;
      return { factor: f, radius: 10 * h * h, say: v.height === 100 ? "circle" : f < 10 ? "oval" : "slit" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], h = Math.min(v.height / 100, 0.998), b = A * h, i, j, s, y, x, one, two, k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + (X - HALF) + '" y="' + (Y - UP) + '" width="' + 2 * HALF + '" height="' + 2 * UP + '" fill="' + STEEL + '" fill-opacity="0.15" stroke="' + STEEL + '"/>');
      for (i = 0; i < N / 2; i++) {
        k = (i + 0.5) * (HALF - 12) * 2 / N; one = []; two = [];
        for (j = 0; j <= 24; j++) {
          s = j / 24; y = UP * s * s; x = place(k, y, A, b);
          one.push(t.f2(X + x) + " " + t.f2(Y + y)); two.push(t.f2(X + x) + " " + t.f2(Y - y));
        }
        s = two.reverse().concat(one.slice(1)).join("L");
        out.push('<path d="M' + s + '" fill="none" stroke="' + PULL + '" stroke-width="1.4"/>');
        out.push('<g transform="translate(' + 2 * X + ' 0) scale(-1 1)"><path d="M' + s + '" fill="none" stroke="' + PULL + '" stroke-width="1.4"/></g>');
      }
      out.push('<ellipse cx="' + X + '" cy="' + Y + '" rx="' + A + '" ry="' + t.f2(b) + '" class="bg" stroke="' + STEEL + '" stroke-width="1.8"/>');
      out.push('<circle cx="' + (X - A) + '" cy="' + Y + '" r="4" fill="' + CRACK + '"/><circle cx="' + (X + A) + '" cy="' + Y + '" r="4" fill="' + CRACK + '"/>');
      s = 200 * Math.min(1, m.factor / 45);
      out.push('<rect x="350" y="' + t.f2(270 - s) + '" width="34" height="' + t.f2(s) + '" fill="' + CRACK + '" fill-opacity="0.75"/>');
      out.push('<line class="axis" x1="340" y1="270" x2="394" y2="270"/><line x1="340" y1="' + t.f2(270 - 200 / 45) + '" x2="394" y2="' + t.f2(270 - 200 / 45) + '" stroke="' + PULL + '" stroke-width="1.6"/>');
      out.push('<text class="num" x="367" y="' + t.f2(262 - s) + '" text-anchor="middle">' + t.num(m.factor, 1) + "</text>");
      out.push('<text class="lab" x="367" y="290" text-anchor="middle">' + (vi ? "ở mép lỗ" : "at the edge") + '</text><text class="lab" x="367" y="306" text-anchor="middle">' + (vi ? "xanh: ở xa lỗ" : "blue: far away") + "</text>");
      return out.join("");
    },
  };
})());
