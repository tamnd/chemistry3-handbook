/* P9, chapter 1: the energy of a mole of photons against the wavelength, with three bonds as levels; see figure.yaml. The still picture is
   figs/P9/p9-01-plots.py (slide). */
chbFigure("colour-to-kilojoules", (function () {
  var W = 420, H = 250, K = 119626.565638697, MARKS = [[250, 91, 75, 110], [385, 91, 58, 134], [420, 91, 43, 184], [450, 29, 78, 216], [490, 14, 116, 144], [530, 21, 128, 61], [575, 138, 122, 0], [600, 194, 90, 12], [650, 192, 34, 34], [750, 139, 26, 26]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function hue(nm) {
    var k = 0, a, b, u, out = "#";
    while (k < MARKS.length - 2 && nm > MARKS[k + 1][0]) k += 1;
    a = MARKS[k];
    b = MARKS[k + 1];
    u = (nm - a[0]) / (b[0] - a[0]);
    [1, 2, 3].forEach(function (i) { out += ("0" + Math.round(a[i] + u * (b[i] - a[i])).toString(16)).slice(-2); });
    return out;
  }
  function light(x0, y0, x1, y1, nm, w) {
    var long = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), ux = (x1 - x0) / long, uy = (y1 - y0) / long, bx = x1 - 8 * ux, by = y1 - 8 * uy;
    return '<line stroke-width="' + w + '" ' + ink("stroke", hue(nm)) + ' x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + bx.toFixed(1) + '" y2="' + by.toFixed(1) + '"/><path ' + ink("fill", hue(nm)) + ' d="M' +
      x1.toFixed(1) + " " + y1.toFixed(1) + "L" + (bx - 4 * uy).toFixed(1) + " " + (by + 4 * ux).toFixed(1) + "L" + (bx + 4 * uy).toFixed(1) + " " + (by - 4 * ux).toFixed(1) + 'Z"/>';
  }
  var X0 = 44, X1 = 318, Y0 = 200, Y1 = 28, BONDS = [["O-H", 463.5], ["C-C", 330.8], ["Cl-Cl", 242.6]];

  function px(w) { return X0 + (X1 - X0) * (w - 250) / 500; }
  function py(e) { return Y0 - (Y0 - Y1) * (e - 100) / 400; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = K / v.nm, n = 0;
      BONDS.forEach(function (b) { if (e >= b[1]) n += 1; });
      return { kj: e, ev: e / 96.48533212331, rt: e / 2.47895702960239, bonds: n, say: ["none", "one", "two", "three"][n] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", w, c = hue(v.nm);
      out.push(text("lab", 6, 14, vi ? "kJ cho mỗi mol photon" : "kJ for each mole of photons", "start"));
      [100, 200, 300, 400, 500].forEach(function (q) {
        out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(q).toFixed(1) + '" y2="' + py(q).toFixed(1) + '"/>', text("num", X0 - 6, py(q) + 4, t.num(q, 0), "end"));
      });
      for (w = 250; w < 750; w += 10) out.push('<rect x="' + px(w).toFixed(1) + '" y="' + (Y0 - 7) + '" width="' + (px(w + 10) - px(w) + 0.3).toFixed(1) + '" height="7" fill="' + hue(w + 5) + '"' + (w < 400 || w >= 700 ? ' fill-opacity="0.35"' : "") + "/>");
      [300, 400, 500, 600, 700].forEach(function (q) { out.push(text("num", px(q), Y0 + 15, t.num(q, 0))); });
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>', text("lab", (X0 + X1) / 2, Y0 + 34, vi ? "bước sóng, nm" : "wavelength, nm"));
      BONDS.forEach(function (b) {
        var paid = m.kj >= b[1];
        out.push('<line stroke-width="' + (paid ? 2 : 1) + '"' + (paid ? "" : ' stroke-dasharray="4 4"') + " " + ink("stroke", paid ? "#15803D" : "#6B7280") + ' x1="' + X0 + '" x2="' + X1 + '" y1="' + py(b[1]).toFixed(1) + '" y2="' + py(b[1]).toFixed(1) + '"/>');
        out.push(text("lab", X1 + 6, py(b[1]) + 1, b[0] + ", " + t.num(b[1], 0), "start"));
        out.push(text("num", X1 + 6, py(b[1]) + 15, paid ? (vi ? "đủ lớn" : "large enough") : (vi ? "quá nhỏ" : "too small"), "start"));
      });
      for (w = 250; w <= 750; w += 5) d += (w === 250 ? "M" : "L") + px(w).toFixed(1) + " " + py(K / w).toFixed(1);
      out.push('<path fill="none" stroke-width="1.8" ' + ink("stroke", "#6B7280") + ' d="' + d + '"/>');
      out.push('<line stroke-width="3" ' + ink("stroke", c) + ' x1="' + px(v.nm).toFixed(1) + '" x2="' + px(v.nm).toFixed(1) + '" y1="' + Y0 + '" y2="' + py(m.kj).toFixed(1) + '"/><circle r="5" ' + ink("fill", c) + ' cx="' + px(v.nm).toFixed(1) + '" cy="' + py(m.kj).toFixed(1) + '"/>');
      return out.join("");
    },
  };
})());
