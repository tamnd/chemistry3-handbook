/* P2, chapter 13: the three forms of the carbon in sea water at one pH, as curves and as a hundred particles. The two constants are
   those of dickson2007 at 25.75 °C and salinity 35.00, the mean water of the last ten trips; see figure.yaml. The colours are
   those of the chapter (figs/P2/_p2_13.py), mixed with the ink of the page. */
chbFigure("carbon-at-a-ph", (function () {
  var W = 400, H = 226, K1 = 1.4424960053903504e-6, K2 = 1.1117038655863411e-9, COL = ["#1D4ED8", "#3F7D20", "#B45309"];
  var X0 = 38, X1 = 246, Y0 = 188, Y1 = 26, LOW = 4, HIGH = 12;

  function parts(p) {
    var h = Math.pow(10, -p), d = h * h + K1 * h + K1 * K2;
    return [h * h / d, K1 * h / d, K1 * K2 / d];
  }
  function X(p) { return X0 + (X1 - X0) * (p - LOW) / (HIGH - LOW); }
  function Y(q) { return Y0 - (Y0 - Y1) * q; }
  function ink(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + '%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function seg(c, a, b, d, e) {
    return '<line class="' + c + '" x1="' + X(a).toFixed(2) + '" y1="' + Y(b).toFixed(2) + '" x2="' + X(d).toFixed(2) + '" y2="' + Y(e).toFixed(2) + '"/>';
  }
  // a hundred particles: whole numbers that add up to 100, the largest rests are rounded up
  function hundred(s) {
    var n = s.map(function (q) { return Math.floor(100 * q); }), left = 100 - n[0] - n[1] - n[2];
    [0, 1, 2].sort(function (a, b) { return (100 * s[b] - n[b]) - (100 * s[a] - n[a]); }).slice(0, left).forEach(function (j) { n[j] += 1; });
    return n;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = parts(v.ph);
      return { s: s, gas: 100 * s[0], bi: 100 * s[1], carb: 100 * s[2], charge: s[1] + 2 * s[2],
        say: v.ph < 5.84 ? "gas" : v.ph < 8.035 ? "left" : v.ph < 8.115 ? "today" : v.ph < 8.95 ? "right" : "base" };
    },
    draw: function (v, m, t) {
      var out = [], j, i, k = 0, n = hundred(m.s), pts;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.25, 0.5, 0.75, 1].forEach(function (y) {
        if (y) out.push(seg("grid", LOW, y, HIGH, y));
        out.push(text("num", X0 - 5, Y(y) + 3.5, 100 * y, "end"));
      });
      [4, 6, 8, 10, 12].forEach(function (x) { out.push(text("num", X(x), Y0 + 14, x)); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X1 + 6) + '" y2="' + Y0 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>');
      out.push(text("lab", X0 + 6, Y1 - 9, "%", "start"));
      out.push(text("lab", X1 + 6, Y0 + 30, "pH", "end"));
      out.push(seg("alt", v.ph, 0, v.ph, 1));
      for (j = 0; j < 3; j++) {
        for (pts = [], i = 0; i <= 160; i++) { pts.push(t.f2(X(LOW + i / 20)) + "," + t.f2(Y(parts(LOW + i / 20)[j]))); }
        out.push('<polyline fill="none" stroke-width="1.7" ' + ink("stroke", COL[j]) + ' points="' + pts.join(" ") + '"/>');
        out.push('<circle r="3.6" ' + ink("fill", COL[j]) + ' cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(m.s[j])) + '"/>');
      }
      for (j = 0; j < 3; j++) {
        for (i = 0; i < n[j]; i++, k++) {
          out.push('<circle r="5" ' + ink("fill", COL[j], j === 1 ? 45 : 85) + ' cx="' + (274 + 12.6 * (k % 10)).toFixed(1) + '" cy="' + (44 + 12.6 * Math.floor(k / 10)).toFixed(1) + '"/>');
        }
      }
      ["CO₂", "HCO₃⁻", "CO₃²⁻"].forEach(function (s, q) {
        out.push('<circle r="4" ' + ink("fill", COL[q], q === 1 ? 45 : 85) + ' cx="' + [262, 300, 350][q] + '" cy="' + (Y0 + 10) + '"/>');
        out.push(text("num", [268, 306, 356][q], Y0 + 14, s, "start"));
      });
      return out.join("");
    }
  };
})());
