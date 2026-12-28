/* M1, chapter 3: the measured curve of SRM 1475 in equal strips. ROWS are the 57 lines of the certificate: log M and the percentage of the mass below. */
chbFigure("cut-into-strips", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", X0 = 20, X1 = 340, Y0 = 232, Y1 = 44,
    ROWS = [[2.8, 0], [2.865, 0.005], [2.929, 0.02], [2.992, 0.052], [3.056, 0.105], [3.119, 0.185], [3.181, 0.343], [3.243, 0.475], [3.305, 0.706], [3.366, 0.999], [3.427, 1.38], [3.488, 1.88], [3.548, 2.51], [3.607, 3.3], [3.667, 4.28], [3.725, 5.46], [3.784, 6.87], [3.842, 8.56], [3.9, 10.5], [3.957, 12.7], [4.014, 15.2], [4.07, 18.1], [4.126, 21.5], [4.182, 25.2], [4.237, 29.3], [4.292, 33.7], [4.346, 38.5], [4.4, 43.4], [4.454, 48.5], [4.507, 53.5], [4.56, 58.3], [4.612, 62.9], [4.664, 67.3], [4.715, 71.4], [4.766, 75.1], [4.817, 78.5], [4.868, 81.6], [4.918, 84.4], [4.967, 86.7], [5.016, 88.9], [5.065, 90.7], [5.113, 92.2], [5.161, 93.7], [5.209, 94.8], [5.256, 95.8], [5.303, 96.6], [5.349, 97.3], [5.395, 97.9], [5.44, 98.4], [5.485, 98.7], [5.53, 99.1], [5.574, 99.3], [5.618, 99.5], [5.662, 99.7], [5.705, 99.8], [5.789, 99.9], [5.87, 100]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function disc(x, y) { return '<circle r="5" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + ink("fill", BLUE) + "/>"; }
  function diamond(x, y) { return '<path class="bg" stroke-width="2" d="M' + (x - 6).toFixed(1) + " " + y.toFixed(1) + 'l6 -6l6 6l-6 6z" ' + ink("stroke", ORANGE) + "/>"; }
  function number(v, vi) { return String(Math.round(v / 100) * 100).replace(/(\d)(?=(\d{3})+$)/g, vi ? "$1\u202f" : "$1,"); }
  function below(x) {
    var i, a, b;
    if (x <= ROWS[0][0]) { return 0; }
    for (i = 1; i < ROWS.length; i++) { a = ROWS[i - 1]; b = ROWS[i]; if (x <= b[0]) { return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]); } }
    return 100;
  }
  function edge(k, n) { return 2.80 + 3.07 * k / n; }
  function px(x) { return X0 + (X1 - X0) * (x - 2.7) / 3.3; }
  function py(h) { return Y0 - (Y0 - Y1) * h / 5.4; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var k, a, b, w, m, mass = 0, up = 0, down = 0;
      for (k = 0; k < v.n; k++) {
        a = edge(k, v.n); b = edge(k + 1, v.n); w = (below(b) - below(a)) / 100; m = Math.pow(10, (a + b) / 2);
        mass += w; up += w * m; down += w / m;
      }
      return { mn: mass / down, mw: up / mass, say: v.n < 8 ? "rough" : v.n < 20 ? "better" : "still" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], soft = [], k, a, b, h, x, gap = vi ? "\u202f" : ",";
      for (k = 0; k < v.n; k++) {
        a = edge(k, v.n); b = edge(k + 1, v.n); h = py(0.05 * (below(b) - below(a)) / (b - a));
        out.push('<rect x="' + px(a).toFixed(1) + '" y="' + h.toFixed(1) + '" width="' + (px(b) - px(a)).toFixed(1) + '" height="' + (Y0 - h).toFixed(1) + '" fill-opacity="0.25" fill="' + ORANGE + '" stroke-width="1" ' + ink("stroke", ORANGE) + "/>");
      }
      for (x = 2.7; x <= 6; x += 0.02) { soft.push([px(x), py((below(x + 0.045) - below(x - 0.045)) * 0.05 / 0.09)]); }
      out.push(path(soft, GREY, 1.4), line(X0, Y0, X1, Y0, GREY, 1.4));
      ["1000", "10" + gap + "000", "100" + gap + "000"].forEach(function (s, i) { out.push(line(px(3 + i), Y0, px(3 + i), Y0 + 5, GREY, 1.2), words(px(3 + i), Y0 + 19, s, "middle")); });
      out.push(words(X1, 280, vi ? "khối lượng mol, g/mol, thang logarit" : "molar mass in g/mol, logarithmic", "end"));
      out.push(words(X0, 24, v.n + (vi ? " dải rộng bằng nhau" : " equal strips"), "start", true));
      [[400, BLUE, 10, 20, m.mn, 18310, vi ? "theo số mạch" : "by number"], [494, ORANGE, 45, 60, m.mw, 53070, vi ? "theo khối lượng" : "by mass"]].forEach(function (s, i) {
        function y(q) { return Y0 - (Y0 - 56) * (q / 1000 - s[2]) / (s[3] - s[2]); }
        var q;
        for (q = s[2]; q <= s[3]; q += 5) { out.push(line(s[0] - 5, y(1000 * q), s[0], y(1000 * q), GREY, 1.2), words(s[0] - 8, y(1000 * q) + 4, q + gap + "000", "end")); }
        out.push(line(s[0], y(1000 * s[2]), s[0], y(1000 * s[3]), GREY, 1.4), line(s[0], y(s[5]), s[0] + 34, y(s[5]), GREY, 1.6, true));
        out.push(i ? diamond(s[0] + 17, y(s[4])) : disc(s[0] + 17, y(s[4])), words(i ? 536 : s[0] - 8, 38, s[6], i ? "end" : "middle", true));
      });
      out.push(line(368, 276, 388, 276, GREY, 1.6, true), words(394, 280, vi ? "giấy chứng nhận" : "the certificate", "start"));
      return out.join("");
    }
  };
})());
