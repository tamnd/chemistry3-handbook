/* F5, chapter 6: a bell with two limits that the reader moves, and the share of the area between them; see figure.yaml.
   The still twin is figs/F5/f5-06-strips.py. */
chbFigure("move-the-limits", (function () {
  var W = 420, H = 240, X0 = 20, X1 = 400, Y0 = 190, Y1 = 34, BLUE = "#1D4ED8", OVER = "#B3500A";

  function X(s) { return X0 + (X1 - X0) * (s + 4.3) / 8.6; }
  function Y(h) { return Y0 - (Y0 - Y1) * h; }
  function bell(s) { return Math.exp(-s * s / 2); }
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
  function under(a, b, hex, o) { return area([X(a).toFixed(1) + "," + Y0].concat(curve(bell, a, b, 60), [X(b).toFixed(1) + "," + Y0]), hex, o); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var front = 50 * (1 - erf(-v.a / Math.SQRT2)), back = 50 * (1 - erf(v.b / Math.SQRT2)), inside = 100 - front - back;
      return { inside: inside, front: front, back: back, say: inside > 99.5 ? "all" : front > 1.5 * back ? "front" : back > 1.5 * front ? "back" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(under(-4.3, v.a, OVER, 0.5), under(v.b, 4.3, OVER, 0.5));
      if (v.b > v.a) out.push(under(v.a, v.b, BLUE, 0.22));
      out.push(path(curve(bell, -4.3, 4.3, 120), 'stroke-width="2"'), line("axis", X0, Y0, X1, Y0));
      [-4, -3, -2, -1, 0, 1, 2, 3, 4].forEach(function (s) { out.push(line("axis", X(s), Y0, X(s), Y0 + 4), text("num", X(s), Y0 + 16, s < 0 ? "−" + -s : s)); });
      out.push(stroke(X(v.a), Y0, X(v.a), Y(0.72), BLUE, 2.4), stroke(X(v.b), Y0, X(v.b), Y(0.72), BLUE, 2.4));
      out.push(text("lab", 210, 20, (vi ? "phần nằm giữa hai giới hạn: " : "between the limits: ") + t.num(m.inside, 1) + " %"));
      out.push(text("lab", 210, Y0 + 36, vi ? "khoảng cách tới đỉnh, tính theo σ" : "distance from the top, in σ"));
      return out.join("");
    }
  };
})());
