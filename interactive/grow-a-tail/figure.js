/* F5, chapter 6: a bell whose parts come late by a waiting time tau, with its top, its height and its asymmetry; see figure.yaml.
   The still twin is figs/F5/f5-06-tail.py. */
chbFigure("grow-a-tail", (function () {
  var W = 420, H = 250, X0 = 40, X1 = 406, Y0 = 200, Y1 = 32, BLUE = "#1D4ED8", OVER = "#B3500A", ROOT = Math.sqrt(2 * Math.PI);

  function X(s) { return X0 + (X1 - X0) * (s + 4) / 16; }
  function Y(h) { return Y0 - (Y0 - Y1) * h / 42; }
  function bell(s) { return 100 / ROOT * Math.exp(-s * s / 2); }
  // The error function from a series with positive terms only, so nothing cancels. Right to about 15 digits for |x| < 6.
  function erf(x) {
    var term = x, sum = x, n = 0;
    while (Math.abs(term) > 1e-18 * Math.abs(sum) && n < 400) { n += 1; term *= 2 * x * x / (2 * n + 1); sum += term; }
    return 2 / Math.sqrt(Math.PI) * Math.exp(-x * x) * sum;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function stroke(x1, y1, x2, y2, hex, w) {
    return '<line stroke-width="' + w + '" ' + ink("stroke", hex) + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>';
  }
  // the points of a curve from a to b
  function curve(f, a, b, n) {
    var pts = [], i, x;
    for (i = 0; i <= n; i++) { x = a + (b - a) * i / n; pts.push(X(x).toFixed(1) + "," + Y(f(x)).toFixed(1)); }
    return pts;
  }
  function path(pts, extra) { return '<polyline class="axis" fill="none" ' + (extra || "") + ' points="' + pts.join(" ") + '"/>'; }
  function area(pts, hex, o) { return '<polygon fill="' + hex + '" fill-opacity="' + o + '" points="' + pts.join(" ") + '"/>'; }
  // exp(z z) erfc(z) for z >= 0: near zero from the series, further out from the continued fraction
  function scaled(z) {
    var k, f;
    if (z < 2) return Math.exp(z * z) * (1 - erf(z));
    f = z;
    for (k = 120; k > 0; k--) f = z + k / 2 / f;
    return 1 / (Math.sqrt(Math.PI) * f);
  }
  function tailed(tau) {
    if (tau === 0) return bell;
    return function (s) {
      var z = (1 / tau - s) / Math.SQRT2;
      if (z >= 0) return 50 / tau * Math.exp(-s * s / 2) * scaled(z);
      return 50 / tau * (2 * Math.exp(1 / (2 * tau * tau) - s / tau) - Math.exp(-s * s / 2) * scaled(-z));
    };
  }
  function halve(g, a, b) {
    var i, c, first = g(a) > 0;
    for (i = 0; i < 90; i++) { c = (a + b) / 2; if ((g(c) > 0) === first) a = c; else b = c; }
    return (a + b) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = tailed(v.tau), top = 0, h, a, b, asym;
      // the top lies where the curve crosses the bell without a tail
      if (v.tau > 0) top = halve(function (s) { return bell(s) - f(s); }, 0, 3);
      h = f(top);
      a = halve(function (s) { return f(s) - h / 10; }, -6, top);
      b = halve(function (s) { return f(s) - h / 10; }, top, 30);
      asym = (b - top) / (top - a);
      return { top: top, height: h, asym: asym, area: 100, a: a, b: b, say: v.tau === 0 ? "bell" : asym < 1.2 ? "little" : asym < 1.8 ? "some" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = tailed(v.tau), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], pts = curve(f, -4, 12, 200);
      out.push(area([X(-4).toFixed(1) + "," + Y0].concat(pts, [X(12).toFixed(1) + "," + Y0]), BLUE, 0.2));
      out.push(path(curve(bell, -4, 12, 160), 'stroke-width="1.3" stroke-dasharray="4 3"'), path(pts, 'stroke-width="2"'));
      out.push(stroke(X(m.a), Y(m.height / 10), X(m.top), Y(m.height / 10), BLUE, 2.4), stroke(X(m.top), Y(m.height / 10), X(m.b), Y(m.height / 10), OVER, 2.4));
      out.push("<circle " + ink("fill", BLUE) + ' r="4" cx="' + X(m.top).toFixed(1) + '" cy="' + Y(m.height).toFixed(1) + '"/>');
      [0, 20, 40].forEach(function (h) { out.push(line("axis", X0 - 4, Y(h), X0, Y(h)), text("num", X0 - 7, Y(h) + 3.5, h, "end")); });
      [-4, -2, 0, 2, 4, 6, 8, 10, 12].forEach(function (s) { out.push(line("axis", X(s), Y0, X(s), Y0 + 4), text("num", X(s), Y0 + 16, s < 0 ? "−" + -s : s)); });
      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 4));
      out.push(text("lab", X0 - 22, 16, vi ? "tín hiệu" : "signal", "start"), text("lab", X1, 40, (vi ? "chiều cao " : "height ") + t.num(m.height, 1), "end"));
      out.push(text("lab", X1, 58, (vi ? "độ bất đối xứng " : "asymmetry ") + t.num(m.asym, 2), "end"), text("lab", X1, 76, (vi ? "diện tích " : "area ") + "100", "end"));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "thời gian, tính theo σ" : "time, in σ"));
      return out.join("");
    }
  };
})());
