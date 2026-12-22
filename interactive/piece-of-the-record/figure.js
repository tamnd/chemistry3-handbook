/* P2, chapter 13: the line through one piece of the Hawaii record. The dots are yearly means of the pH, 1989 to 2023, from
   data/P2/hot-carbon (dore2025, CC BY 4.0), rounded to four digits. The slope is that of least squares; see figure.yaml. */
chbFigure("piece-of-the-record", (function () {
  var W = 400, H = 226, FIRST = 1989, LAST = 2023, PH = [8.1075, 8.1186, 8.1111, 8.1075, 8.1099, 8.107, 8.1038, 8.096, 8.0999, 8.0943, 8.0952, 8.0868, 8.0874, 8.089, 8.0934, 8.0906, 8.0826, 8.0868,
    8.0768, 8.079, 8.0755, 8.0779, 8.0784, 8.0678, 8.0689, 8.071, 8.067, 8.0696, 8.0646, 8.0632, 8.0517, 8.0528, 8.0562, 8.042, 8.0373];
  var X0 = 44, X1 = 384, Y0 = 188, Y1 = 22, LOW = 8.02, HIGH = 8.13;

  function fit(from, n) {
    var i, mx = from + (n - 1) / 2, my = 0, sxx = 0, sxy = 0, rest = 0, d;
    for (i = 0; i < n; i++) my += PH[from - FIRST + i] / n;
    for (i = 0; i < n; i++) { d = from + i - mx; sxx += d * d; sxy += d * (PH[from - FIRST + i] - my); }
    for (i = 0; i < n; i++) { d = PH[from - FIRST + i] - my - sxy / sxx * (from + i - mx); rest += d * d; }
    return { x: mx, y: my, slope: sxy / sxx, error: Math.sqrt(rest / (n - 2) / sxx) };
  }
  var ALL = fit(FIRST, PH.length);

  function X(y) { return X0 + (X1 - X0) * (y - 1988) / 36; }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - LOW) / (HIGH - LOW); }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var from = Math.min(v.start, LAST - v.years + 1), f = fit(from, v.years);      // a piece that would leave the record moves back
      return { from: from, f: f, slope: 1000 * f.slope, error: 1000 * f.error,
        say: v.years === PH.length ? "all" : f.slope > 0 ? "rises" : -f.slope < 2 * f.error ? "unsure" : "falls" };
    },
    draw: function (v, m, t) {
      var out = [], end = m.from + v.years - 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [8.02, 8.04, 8.06, 8.08, 8.1, 8.12].forEach(function (y) {
        if (y > LOW) out.push(seg("grid", 1988, y, 2024, y));
        out.push(text("num", X0 - 6, Y(y) + 3.5, t.num(y, 2), "end"));
      });
      [1990, 2000, 2010, 2020].forEach(function (x) { out.push(seg("grid", x, LOW, x, HIGH)); out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 6) + '"/>');
      out.push(text("lab", X0 + 6, Y1 - 6, "pH", "start"));
      out.push(seg("alt", 1988.5, ALL.y + ALL.slope * (1988.5 - ALL.x), 2023.5, ALL.y + ALL.slope * (2023.5 - ALL.x)));
      PH.forEach(function (p, i) {
        var y = FIRST + i, on = y >= m.from && y <= end;
        out.push('<circle ' + (on ? 'class="dot-a" r="3.4"' : 'r="2.2" style="fill:color-mix(in srgb, var(--ink, #1a1a1a) 35%, transparent)"') + ' cx="' + t.f2(X(y)) + '" cy="' + t.f2(Y(p)) + '"/>');
      });
      out.push(seg("path", m.from - 0.4, m.f.y + m.f.slope * (m.from - 0.4 - m.f.x), end + 0.4, m.f.y + m.f.slope * (end + 0.4 - m.f.x)));
      return out.join("");
    }
  };
})());
