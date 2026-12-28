/* P9, chapter 12: how deep one colour of sunlight gets through the ozone; see figure.yaml. NN has the ozone molecules above 0, 1, 2 ... 75 km in units of
   10^16 for each cm2, SHADOW the cross section of ozone at 250, 255 ... 330 nm in 10^-20 cm2. Still picture: figs/P9/p9-12-plots.py (floors). */
chbFigure("floor-by-floor", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 330, Y0 = 226, Y1 = 26, LINE = "#6D28D9", MARK = "#B45309", GREY = "#6B7280";
  var NN = [934, 927.2, 920.4, 913.9, 907.8, 902, 896.3, 890.4, 884.1, 876.4, 866.3, 852.8, 834.8, 813.8,
    791.1, 766.1, 738.1, 705.9, 668.2, 626, 580.1, 532.2, 483.8, 436, 389.8, 345.7, 304.1, 265.8,
    231.4, 200.8, 173.8, 149.8, 128.3, 109.1, 92.2, 77.3, 64.2, 52.87, 43.27, 35.21, 28.47, 22.93,
    18.42, 14.75, 11.7, 9.227, 7.275, 5.749, 4.554, 3.616, 2.861, 2.267, 1.812, 1.461, 1.174, 0.942,
    0.7575, 0.6088, 0.4845, 0.3822, 0.2992, 0.2322, 0.1778, 0.1338, 0.098, 0.06993, 0.0491, 0.03433, 0.0244, 0.01743,
    0.0115, 0.006901, 0.0039, 0.001825, 2.834e-7, 0];
  var SHADOW = [1104, 1148, 1085, 961.5, 771.2, 573.8, 392.1, 241.1, 137.8, 73.91, 38.03, 19.42, 9.927, 5.01,
    2.49, 1.2, 0.617];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function depth(v, k) { return SHADOW[Math.round((v.nm - 250) / 5)] * v.ozone / 100 * 1e-4 * NN[k]; }
  function px(s) { return X0 + s * (X1 - X0); }
  function py(z) { return Y0 - z / 70 * (Y0 - Y1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 74, a, b, z;
      while (k > 0 && depth(v, k) < 1) k -= 1;
      a = depth(v, k);
      b = depth(v, k + 1);
      z = a < 1 ? 0 : k + (a - 1) / (a - b);
      return { floor: z, share: 100 * Math.exp(-depth(v, 0)), say: a < 1 ? "none" : z >= 35 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "", g, q = px(Math.exp(-1)), top = 0;
      for (k = 0; k < 75; k += 1) top = Math.max(top, NN[k] - NN[k + 1]);
      for (k = 0; k < 70; k += 1) {
        g = (NN[k] - NN[k + 1]) / top * v.ozone / 150;
        out.push('<rect x="350" width="44" y="' + py(k + 1).toFixed(1) + '" height="' + ((Y0 - Y1) / 70 + 0.3).toFixed(1) + '" fill-opacity="' + (0.75 * g).toFixed(2) + '" ' + ink("fill", LINE) + "/>");
      }
      out.push('<rect x="350" y="' + Y1 + '" width="44" height="' + (Y0 - Y1) + '" fill="none" ' + ink("stroke", GREY) + "/>", text("lab", 372, 242, "ozone"));
      for (k = 0; k <= 60; k += 20) out.push('<line class="axis" x1="' + (X0 - 4) + '" x2="' + X0 + '" y1="' + py(k) + '" y2="' + py(k) + '"/>', text("num", X0 - 8, py(k) + 4, String(k), "end"));
      [0, 0.5, 1].forEach(function (s) { out.push(text("num", px(s), 242, t.num(100 * s, 0))); });
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/>');
      out.push(text("lab", 8, 14, vi ? "độ cao, km" : "height, km", "start"), text("lab", (X0 + X1) / 2, 262, vi ? "phần ánh sáng còn lại, phần trăm" : "light that is left, percent"));
      out.push('<line stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' x1="' + q.toFixed(1) + '" x2="' + q.toFixed(1) + '" y1="' + Y0 + '" y2="' + Y1 + '"/>', text("num", q, 20, "37"));
      for (k = 0; k <= 70; k += 1) d += (k ? "L" : "M") + px(Math.exp(-depth(v, k))).toFixed(1) + " " + py(k).toFixed(1);
      out.push('<path fill="none" stroke-width="2.6" ' + ink("stroke", LINE) + ' d="' + d + '"/>');
      if (m.say !== "none") out.push('<circle r="5" ' + ink("fill", MARK) + ' cx="' + q.toFixed(1) + '" cy="' + py(m.floor).toFixed(1) + '"/>', text("lab", q + 10, py(m.floor) + 18, t.num(m.floor, 0) + " km", "start"));
      return out.join("");
    },
  };
})());
