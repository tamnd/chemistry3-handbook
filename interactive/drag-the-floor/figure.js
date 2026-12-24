/* F5, chapter 6: a peak on a floor that climbs, and a straight floor whose two ends the reader moves; see figure.yaml.
   The still twin is figs/F5/f5-06-floor.py. */
chbFigure("drag-the-floor", (function () {
  var W = 420, H = 262, X0 = 44, X1 = 404, Y0 = 210, Y1 = 34, BLUE = "#1D4ED8", OVER = "#B3500A";
  var BELL = 300.795220508776;      // 40 mV high, sigma 3 s, from 0 to 30 s, in mV s

  function X(s) { return X0 + (X1 - X0) * s / 30; }
  function Y(h) { return Y0 - (Y0 - Y1) * h / 50; }
  function truth(s) { return 4 + 6 * s / 30; }
  function signal(s) { return truth(s) + 40 * Math.exp(-(s - 15) * (s - 15) / 18); }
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

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var off = 210 - 15 * (v.l + v.r);
      return { area: BELL + off, extra: off, say: v.l === 4 && v.r === 10 ? "right" : off === 0 ? "luck" : off > 0 ? "much" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function mine(s) { return v.l + (v.r - v.l) * s / 30; }
      function high(s) { return Math.max(signal(s), mine(s)); }
      function low(s) { return Math.min(signal(s), mine(s)); }
      out.push(area(curve(high, 0, 30, 150).concat(curve(mine, 0, 30, 150).reverse()), BLUE, 0.22));      // counted with plus
      out.push(area(curve(mine, 0, 30, 150).concat(curve(low, 0, 30, 150).reverse()), OVER, 0.55));       // counted with minus
      [0, 10, 20, 30, 40, 50].forEach(function (h) { out.push(line("axis", X0 - 4, Y(h), X0, Y(h)), text("num", X0 - 7, Y(h) + 3.5, h, "end")); });
      [0, 10, 20, 30].forEach(function (s) { out.push(line("axis", X(s), Y0, X(s), Y0 + 4), text("num", X(s), Y0 + 16, s)); });
      out.push(line("axis", X0, Y0, X1, Y0), line("axis", X0, Y0, X0, Y1 - 4));
      out.push(path(curve(signal, 0, 30, 150), 'stroke-width="2"'), path(curve(truth, 0, 30, 1), 'stroke-width="1.4" stroke-dasharray="4 3"'));
      out.push(stroke(X(0), Y(v.l), X(30), Y(v.r), BLUE, 2.6));
      [[0, v.l], [30, v.r]].forEach(function (p) { out.push("<circle " + ink("fill", BLUE) + ' r="4.5" cx="' + X(p[0]).toFixed(1) + '" cy="' + Y(p[1]).toFixed(1) + '"/>'); });
      out.push(text("lab", X0 - 26, 16, vi ? "tín hiệu (mV)" : "signal (mV)", "start"), text("lab", X1, 16, (vi ? "diện tích " : "area ") + t.num(m.area, 1) + " mV s", "end"));
      out.push(text("lab", (X0 + X1) / 2, Y0 + 36, vi ? "thời gian (s)" : "time (s)"));
      return out.join("");
    }
  };
})());
