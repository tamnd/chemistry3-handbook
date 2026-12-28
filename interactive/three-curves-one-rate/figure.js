/* P9, chapter 12: photons times shadow times yield, for ozone that gives an excited atom, at a height you choose; see figure.yaml. The bands of
   data/E2/ozone-light below 326 nm: EDGE in nm, SUN in 10^12 photons for each cm2 and second, S3 and S2 the shadows of O3 (10^-20 cm2) and O2 (10^-24 cm2),
   PHI the yield at 298 K. U3 (10^18) and U2 (10^22) are the molecules above 0, 5 ... 50 km for each cm2. Still picture: figs/P9/p9-12-plots.py (three_curves). */
chbFigure("three-curves-one-rate", (function () {
  var W = 420, H = 310, X0 = 112, X1 = 408, A = 230, B = 326;
  var EDGE = [175.439, 176.991, 178.571, 180.18, 181.818, 183.486, 185.185, 186.916, 188.679, 190.476, 192.308, 194.175, 196.078, 198.02,
    200, 202.02, 204.082, 206.186, 208.333, 210.526, 212.766, 215.054, 217.391, 219.78, 222.222, 224.719, 227.273, 229.885,
    232.558, 235.294, 238.095, 240.964, 243.902, 246.914, 250, 253.165, 256.41, 259.74, 263.158, 266.667, 270.27, 273.973,
    277.778, 281.69, 285.714, 289.855, 294.118, 298.507, 303.03, 307.692, 312.5, 317.5, 322.5, 327.5];
  var SUN = [0.174, 0.21, 0.238, 0.304, 0.319, 0.293, 0.362, 0.473, 0.561, 0.663, 0.69, 0.956, 1.15, 1.27,
    1.52, 1.78, 2.2, 2.69, 4.54, 7.14, 8.35, 8.39, 10.8, 11.8, 16, 13.4, 14.1, 15.7,
    13.8, 16, 14.5, 22, 19.9, 19.7, 19.4, 29.1, 49.5, 45.3, 107, 120, 110, 104,
    82.4, 152, 215, 348, 340, 322, 423, 495, 544, 593, 695];
  var S3 = [81.1, 79.9, 78.6, 76.3, 72.9, 68.8, 64, 58.8, 53.1, 48, 43.8, 41.1, 36.9, 33,
    32.6, 32.6, 35.1, 41.1, 48.4, 62.6, 85.7, 117, 152, 197, 255, 324, 400, 483,
    579, 686, 797, 900, 1000, 1080, 1130, 1150, 1120, 1060, 965, 834, 692, 542,
    402, 277, 179, 109, 62.4, 34.3, 18.5, 9.8, 5.01, 2.49, 1.2];
  var S2 = [4.61, 5.03, 5.46, 5.88, 6.29, 6.68, 7.04, 7.36, 7.64, 7.87, 8.04, 8.14, 8.17, 8.13,
    8.01, 7.84, 7.63, 7.33, 6.99, 6.45, 5.81, 5.23, 4.71, 4.26, 3.8, 3.35, 2.9, 2.45,
    2.05, 1.69, 1.3, 0.93, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0];
  var PHI = [0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9,
    0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9,
    0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9, 0.9,
    0.9, 0.9, 0.9, 0.95, 0.95, 0.95, 0.93, 0.474, 0.274, 0.0948, 0.011];
  var U3 = [9.34, 9.02, 8.663, 7.661, 5.801, 3.457, 1.738, 0.773, 0.2847, 0.09227, 0.02861];
  var U2 = [450.1, 240.1, 117.7, 53.8, 24.56, 11.32, 5.317, 2.552, 1.275, 0.6623, 0.3544];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function left(v, k) {
    var i = Math.round(v.height / 5);
    return SUN[k] * Math.exp(-(S3[k] * U3[i] * v.ozone / 100 * 0.01 + S2[k] * U2[i] * 0.01));
  }
  function part(v, k) { return left(v, k) * S3[k] * PHI[k] * 1e-3; }
  function wide(k) { return EDGE[k + 1] - EDGE[k]; }
  function px(nm) { return X0 + (Math.min(Math.max(nm, A), B) - A) / (B - A) * (X1 - X0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, best = -1, nm = 0, k, j;
      for (k = 0; k < SUN.length; k += 1) {
        j = part(v, k);
        sum += j;
        if (j / wide(k) > best) {
          best = j / wide(k);
          nm = (EDGE[k] + EDGE[k + 1]) / 2;
        }
      }
      return { rate: sum, strong: nm, say: nm > 300 ? "deep" : nm > 280 ? "middle" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, best = 0;
      var names = vi ? ["photon", "bóng", "hiệu suất", "tích"] : ["photons", "shadow", "yield", "product"], inks = ["#A21CAF", "#6D28D9", "#15803D", "#B45309"];
      for (k = 0; k < SUN.length; k += 1) best = Math.max(best, part(v, k) / wide(k));
      [function (i) { return left(v, i) / wide(i) / 170; }, function (i) { return S3[i] / 1150; }, function (i) { return PHI[i]; }, function (i) { return part(v, i) / wide(i) / best; }].forEach(function (f, r) {
        var y = 72 + 68 * r, d = "M" + X0 + " " + y, h;
        for (k = 0; k < SUN.length; k += 1) {
          if (EDGE[k + 1] > A) {
            h = 50 * Math.min(1, f(k));
            d += "L" + px(EDGE[k]).toFixed(1) + " " + (y - h).toFixed(1) + "L" + px(EDGE[k + 1]).toFixed(1) + " " + (y - h).toFixed(1);
          }
        }
        out.push('<path fill-opacity="0.25" stroke-width="1.8" ' + ink("stroke", inks[r]).replace('style="', 'style="fill:' + inks[r] + ";") + ' d="' + d + "L" + X1 + " " + y + '"/>');
        out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + y + '" y2="' + y + '"/>', text("lab", 8, y - 20, names[r], "start"));
      });
      [240, 260, 280, 300, 320].forEach(function (nm) { out.push('<line class="axis" x1="' + px(nm).toFixed(1) + '" x2="' + px(nm).toFixed(1) + '" y1="276" y2="280"/>', text("num", px(nm), 292, String(nm))); });
      out.push(text("lab", (X0 + X1) / 2, 306, vi ? "bước sóng, nm" : "wavelength, nm"), text("num", 8, 268, vi ? "đỉnh = 1" : "top = 1", "start"));
      out.push('<line stroke-dasharray="4 4" ' + ink("stroke", inks[3]) + ' x1="' + px(m.strong).toFixed(1) + '" x2="' + px(m.strong).toFixed(1) + '" y1="22" y2="276"/>');
      return out.join("");
    },
  };
})());
