/* T6, chapter 2: a law of any order through the readings, with what is left over. See figure.yaml. */
chbFigure("rfd-choose-the-order", (function () {
  var W = 460, H = 330, X0 = 50, X1 = 440, T = 210, Y0 = 186, Y1 = 34, R0 = 300, R1 = 216, TOP = 0.26;
  var ROWS = [[0, 1], [3, 0.96], [6, 0.91], [9, 0.85], [12, 0.8], [15, 0.76], [18, 0.74], [21, 0.69], [24, 0.66], [50, 0.5], [75, 0.4], [100, 0.34], [150, 0.24], [200, 0.2]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function law(n, k, t) {
    if (Math.abs(n - 1) < 1e-9) return Math.exp(-k * t);
    return Math.pow(Math.max(1 + (n - 1) * k * t, 1e-12), -1 / (n - 1));
  }
  function miss(n, k, m) {
    var i, d, s = 0;
    for (i = 1; i < m; i++) { d = ROWS[i][1] - law(n, k, ROWS[i][0]); s += d * d; }
    return Math.sqrt(s / (m - 2));
  }
  function pull(n, k, m) {
    var i, y, s = 0;
    for (i = 1; i < m; i++) {
      y = law(n, k, ROWS[i][0]);
      if (y > 1e-9) s += (ROWS[i][1] - y) * ROWS[i][0] * Math.pow(y, n);
    }
    return s;
  }
  function fit(n, m) {
    var a = 0.002, b = 0.06, i, p, q;
    for (i = 0; i < 90; i++) {
      p = a + 0.382 * (b - a); q = a + 0.618 * (b - a);
      if (miss(n, p, m) < miss(n, q, m)) b = q; else a = p;
    }
    p = (a + b) / 2; a = p - 1e-4; b = p + 1e-4;
    for (i = 0; i < 60; i++) { p = (a + b) / 2; if (pull(n, p, m) < 0) a = p; else b = p; }
    return (a + b) / 2;
  }
  function sx(t) { return X0 + (X1 - X0) * t / T; }
  function sy(c) { return Y0 - (Y0 - Y1) * c; }
  function sr(d) { return (R0 + R1) / 2 - (R0 - R1) / 2 * d / TOP; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = fit(v.order, v.count), s = miss(v.order, k, v.count);
      return { k: 1000 * k, miss: s, tank: 0.9 / (k * Math.pow(0.1, v.order)), say: s < 0.0125 ? "fits" : s < 0.02 ? "near" : "no" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", i, d = "", k = m.k / 1000, r, x, on, blue = ink("#475569");
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function dot(x, y, on) {
        return '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="3.6" style="fill:var(--paper, #fff);stroke:var(--ink, #1a1a1a);stroke-width:1.5;opacity:' + (on ? 1 : 0.3) + '"/>';
      }
      for (i = 0; i <= 1; i += 0.5) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(i)) + '" x2="' + X1 + '" y2="' + t.f2(sy(i)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(i) + 4) + '" text-anchor="end">' + i + "</text>";
      }
      out += '<rect x="' + X0 + '" y="' + t.f2(sr(0.01)) + '" width="' + (X1 - X0) + '" height="' + t.f2(sr(-0.01) - sr(0.01)) + '" style="fill:' + ink("#6B7280") + ';fill-opacity:.25"/>';
      for (i = -0.2; i < 0.3; i += 0.2) {
        r = Math.round(10 * i) / 10;
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sr(i) + 4) + '" text-anchor="end">' + (r < 0 ? "−0.2" : r) + "</text>";
      }
      for (i = 0; i <= 200; i += 50) out += '<text class="num" x="' + t.f2(sx(i)) + '" y="' + (R0 + 15) + '" text-anchor="middle">' + i + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + "M" + X0 + " " + R1 + "V" + R0 + "H" + X1 + '"/>';
      out += '<line class="axis" x1="' + X0 + '" y1="' + t.f2(sr(0)) + '" x2="' + X1 + '" y2="' + t.f2(sr(0)) + '"/>';
      out += '<text class="lab" x="' + X0 + '" y="18" text-anchor="start">' + (vi ? "nồng độ, mol/L" : "concentration, mol/L") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="18" text-anchor="end" style="fill:' + blue + '">' + (vi ? "bậc " : "order ") + t.num(v.order, 1) + "</text>";
      out += '<text class="lab" x="' + X0 + '" y="' + (R1 - 9) + '" text-anchor="start">' + (vi ? "phần còn dư, mol/L" : "left over, mol/L") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="' + (R0 + 28) + '" text-anchor="end">' + (vi ? "thời gian, phút" : "time, minutes") + "</text>";
      for (i = 0; i <= 210; i += 2) d += (i ? "L" : "M") + sx(i).toFixed(2) + " " + sy(law(v.order, k, i)).toFixed(2);
      out += '<path class="path" d="' + d + '" style="stroke:' + blue + '"/>';
      for (i = 0; i < ROWS.length; i++) {
        on = i < v.count; x = sx(ROWS[i][0]); r = ROWS[i][1] - law(v.order, k, ROWS[i][0]);
        out += dot(x, sy(ROWS[i][1]), on);
        if (r <= TOP && r >= -TOP) {
          out += '<line x1="' + t.f2(x) + '" y1="' + t.f2(sr(0)) + '" x2="' + t.f2(x) + '" y2="' + t.f2(sr(r)) + '" style="stroke:' + blue + ";stroke-width:1.4;opacity:" + (on ? 1 : 0.3) + '"/>';
          out += dot(x, sr(r), on);
        } else {
          r = r > 0 ? R1 : R0 - 1;
          out += '<path d="M' + t.f2(x) + " " + t.f2(sr(0)) + "V" + r + "M" + t.f2(x - 4) + " " + (r === R1 ? r + 6 : r - 6) + "L" + t.f2(x) + " " + r + "L" + t.f2(x + 4) + " " + (r === R1 ? r + 6 : r - 6) + '" style="fill:none;stroke:' + blue + ';stroke-width:1.4;opacity:.45"/>';
        }
      }
      return decimals(out, t);
    }
  };
})());
