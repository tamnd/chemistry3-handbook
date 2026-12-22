/* F1, chapter 12: how wrong the short formula for a weak acid is, on a map of pKa and concentration. The true h comes from the
   balance of the charges with the water, by halving, as in figs/F1/f1-12-where-it-holds.py. */
chbFigure("short-formula-map", (function () {
  var W = 440, H = 262, X0 = 48, X1 = 318, Y0 = 212, Y1 = 28, KW = 1e-14, LOW = 2, HIGH = 12;
  var GOOD = "#0F6868", BAD = "#B3471B";

  function full(ka, c) {
    var a = -14, b = 2, m, h, i;
    for (i = 0; i < 60; i++) { m = (a + b) / 2; h = Math.pow(10, m); if (h < ka * c / (h + ka) + KW / h) a = m; else b = m; }
    return Math.pow(10, (a + b) / 2);
  }
  function error(pk, lc) { var ka = Math.pow(10, -pk), c = Math.pow(10, lc); return Math.sqrt(ka * c) / full(ka, c) - 1; }
  function edge(lc, level) {
    var a = -2, b = 16, m, i;
    for (i = 0; i < 40; i++) { m = (a + b) / 2; if (error(m, lc) > level) a = m; else b = m; }
    return Math.min(Math.max((a + b) / 2, LOW), HIGH);
  }
  function X(p) { return X0 + (X1 - X0) * (p - LOW) / (HIGH - LOW); }
  function Y(l) { return Y1 - (Y0 - Y1) * l / 7; }
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #fff))"; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function land(level) {
    var left = [], right = [], i, l;
    for (i = 0; i <= 56; i++) {
      l = -7 + i / 8;
      left.push(X(edge(l, level)).toFixed(1) + "," + Y(l).toFixed(1));
      right.unshift(X(edge(l, -level)).toFixed(1) + "," + Y(l).toFixed(1));
    }
    return left.concat(right).join(" ");
  }
  var FIVE = land(0.05), ONE = land(0.01);     // the land does not move, so it is computed once

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ka = Math.pow(10, -v.pk), c = Math.pow(10, v.x), h = full(ka, c), e = 100 * (Math.sqrt(ka * c) / h - 1);
      var split = 100 * ka / (h + ka), water = 100 * KW / (h * h), off = Math.abs(e);
      return { split: split, water: water, error: e, off: off,
        say: off <= 5 && Math.max(split, water) > 2 * off + 3 ? "luck" : Math.abs(e) <= 1 ? "one" : Math.abs(e) <= 5 ? "five" : e > 0 ? "split" : "water" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], base = 188, tall = 130;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + (X1 - X0) + '" height="' + (Y0 - Y1) + '" fill="#F6E9E4" style="fill:' + mix(BAD, 12) + '"/>');
      out.push('<polygon points="' + FIVE + '" fill="#D3E3E3" stroke="' + GOOD + '" stroke-width=".8" style="fill:' + mix(GOOD, 18) + '"/>');
      out.push('<polygon points="' + ONE + '" fill="#A5C5C5" stroke="' + GOOD + '" stroke-width=".8" style="fill:' + mix(GOOD, 38) + '"/>');
      [2, 4, 6, 8, 10, 12].forEach(function (p) { out.push(text("num", X(p), Y0 + 14, p)); });
      [0, -2, -4, -6].forEach(function (k) {
        out.push(text("num", X0 - 5, Y(k) + 4, k ? '10<tspan dy="-5" font-size="75%">\u2212' + -k + "</tspan>" : "1", "end"));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push(text("lab", X0 - 40, 14, vi ? "nồng độ (mol/L)" : "concentration (mol/L)", "start"));
      out.push(text("lab", X1, Y0 + 32, 'p<tspan class="it">K</tspan><tspan class="sub" dy="3">a</tspan>', "end"));
      out.push('<line class="ref" x1="' + t.f2(X(v.pk)) + '" y1="' + Y0 + '" x2="' + t.f2(X(v.pk)) + '" y2="' + t.f2(Y(v.x)) + '"/>');
      out.push('<line class="ref" x1="' + X0 + '" y1="' + t.f2(Y(v.x)) + '" x2="' + t.f2(X(v.pk)) + '" y2="' + t.f2(Y(v.x)) + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(X(v.pk)) + '" cy="' + t.f2(Y(v.x)) + '"/>');
      // the two terms that the short formula drops, in percent, on one scale from 0 to 100
      out.push('<line class="axis" x1="346" y1="' + base + '" x2="432" y2="' + base + '"/>');
      [["split", 368, vi ? "phân li" : "split"], ["water", 410, vi ? "nước" : "water"]].forEach(function (q) {
        var high = tall * Math.min(100, m[q[0]]) / 100;
        out.push('<rect class="muted" x="' + (q[1] - 13) + '" y="' + (base - tall) + '" width="26" height="' + tall + '"/>');
        out.push('<rect x="' + (q[1] - 13) + '" y="' + t.f2(base - high) + '" width="26" height="' + t.f2(high) + '" fill="' + BAD + '" style="fill:' + mix(BAD, 88) + '"/>');
        out.push(text("num", q[1], base + 14, q[2]) + text("num", q[1], base - tall - 6, t.num(m[q[0]], m[q[0]] < 9.95 ? 1 : 0) + " %"));
      });
      out.push(text("lab", 389, Y0 + 14, vi ? "phần đã bỏ" : "what was dropped"));
      return out.join("");
    },
  };
})());
