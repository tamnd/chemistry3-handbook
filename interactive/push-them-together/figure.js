/* F5, chapter 6: two bells of one width that the reader pushes together, cut at the valley; see figure.yaml.
   The still twin is figs/F5/f5-06-valley.py. */
chbFigure("push-them-together", (function () {
  var W = 420, H = 240, X0 = 14, X1 = 406, Y0 = 190, Y1 = 34, BLUE = "#1D4ED8", GREY = "#64748B";

  function X(s) { return X0 + (X1 - X0) * (s + 4) / 16; }
  function Y(h) { return Y0 - (Y0 - Y1) * h / 1.12; }
  function bell(s) { return Math.exp(-s * s / 2); }
  function both(s, d, h) { return bell(s) + h * bell(s - d); }
  function slope(s, d, h) { return -s * bell(s) + h * (d - s) * bell(s - d); }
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
  // The lowest place between the two tops, or -1. First a walk, then the zero of the slope by halving.
  function valley(d, h) {
    var n = 2000, low = 0, i, a, b, c;
    for (i = 1; i <= n; i++) if (both(d * i / n, d, h) < both(d * low / n, d, h)) low = i;
    if (low === 0 || low === n) return -1;
    a = d * (low - 1) / n;
    b = d * (low + 1) / n;
    for (i = 0; i < 80; i++) { c = (a + b) / 2; if (slope(c, d, h) < 0) a = c; else b = c; }
    return (a + b) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = 4 * v.rs, p = valley(d, v.h), gets, loses, share;
      if (p < 0) return { valley: 0, share: 0, say: "none" };
      gets = 50 * (1 - erf(p / Math.SQRT2)) / v.h;
      loses = 50 * (1 - erf((d - p) / Math.SQRT2));
      share = 100 + gets - loses;
      return { valley: p, share: share, say: v.h === 1 ? "same" : share > 99 ? "good" : share > 95 ? "some" : "bad" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", d = 4 * v.rs, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function sum(s) { return both(s, d, v.h); }
      function under(a, b, hex, o) { return area([X(a).toFixed(1) + "," + Y0].concat(curve(sum, a, b, 100), [X(b).toFixed(1) + "," + Y0]), hex, o); }
      if (m.say === "none") out.push(under(-4, 12, GREY, 0.2));
      else out.push(under(-4, m.valley, GREY, 0.2), under(m.valley, 12, BLUE, 0.25));
      out.push(path(curve(bell, -4, 12, 160), 'stroke-width="1" stroke-dasharray="4 3"'));
      out.push(path(curve(function (s) { return v.h * bell(s - d); }, -4, 12, 160), 'stroke-width="1" stroke-dasharray="4 3"'));
      out.push(path(curve(sum, -4, 12, 200), 'stroke-width="2"'), line("axis", X0, Y0, X1, Y0));
      if (m.say !== "none") out.push(stroke(X(m.valley), Y0, X(m.valley), Y(sum(m.valley) + 0.18), BLUE, 2.4));
      [-4, -2, 0, 2, 4, 6, 8, 10, 12].forEach(function (s) { out.push(line("axis", X(s), Y0, X(s), Y0 + 4), text("num", X(s), Y0 + 16, s < 0 ? "−" + -s : s)); });
      out.push(text("lab", X1, 20, m.say === "none" ? (vi ? "không có thung lũng" : "no valley") : (vi ? "đỉnh thứ hai được " : "the second peak gets ") + t.num(m.share, 1) + " %", "end"));
      out.push(text("lab", 210, Y0 + 36, vi ? "khoảng cách tới đỉnh thứ nhất, tính theo σ" : "distance from the first top, in σ"));
      return out.join("");
    }
  };
})());
