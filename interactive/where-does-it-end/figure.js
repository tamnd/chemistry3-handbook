/* E2, chapter 2: a point on the map of two ratios, and the three shares in the small world; see figure.yaml. */
chbFigure("where-does-it-end", (function () {
  var W = 460, H = 270, X0 = 46, X1 = 300, Y0 = 222, Y1 = 26, RED = "#BE123C", DARK = "#1F2328", INKS = ["#4F6D8F", "#0369A1", "#92400E"];
  var AIR = 1e9, WATER = 7e6, SOIL = 0.02 * 1e-3 * 6.75e7;                                 // m3 of air, m3 of water, and tonnes of soil times its organic carbon
  // name, log Kaw, log Koc, the side of the name
  var KNOWN = [["DDT", -3.47, 5.18, 1], ["benzene", -0.65, 1.85, 1], ["propanone", -2.83, 0.73, -1], ["phenol", -4.65, 1.58, -1]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function px(a) { return X0 + (X1 - X0) * (a + 8) / 10; }
  function py(b) { return Y0 - (Y0 - Y1) * b / 7; }
  function shares(a, b) {
    var p = [Math.pow(10, a) * AIR, WATER, Math.pow(10, b) * SOIL], s = p[0] + p[1] + p[2];
    return p.map(function (q) { return 100 * q / s; });
  }
  var CX = Math.log10(WATER / AIR), CY = Math.log10(WATER / SOIL), END = 7 - Math.log10(AIR / SOIL);
  function land(points, hex, t) {
    return '<polygon fill="' + hex + '" fill-opacity="0.2" points="' + points.map(function (q) { return t.f2(px(q[0])) + "," + t.f2(py(q[1])); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v.kaw, v.koc), k = s.indexOf(Math.max.apply(null, s));
      return { air: s[0], water: s[1], soil: s[2], say: s[k] < 60 ? "between" : ["air", "water", "soil"][k] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, h, y = Y0, s = [m.air, m.water, m.soil];
      var names = vi ? ["không khí", "nước", "đất"] : ["air", "water", "soil"];
      out += land([[CX, 0], [2, 0], [2, 7], [END, 7], [CX, CY]], INKS[0], t) + land([[-8, 0], [CX, 0], [CX, CY], [-8, CY]], INKS[1], t) + land([[-8, CY], [CX, CY], [END, 7], [-8, 7]], INKS[2], t);
      out += text("num", px(0.9), py(0.25), names[0]) + text("num", px(-6.9), py(0.25), names[1]) + text("num", px(-6.9), py(6.3), names[2]);
      for (k = -8; k <= 2; k += 2) out += '<line class="tick" x1="' + px(k) + '" y1="' + Y0 + '" x2="' + px(k) + '" y2="' + (Y0 + 4) + '"/>' + text("num", px(k), Y0 + 17, t.num(k, 0));
      for (k = 0; k <= 7; k++) out += '<line class="tick" x1="' + (X0 - 4) + '" y1="' + py(k) + '" x2="' + X0 + '" y2="' + py(k) + '"/>' + text("num", X0 - 8, py(k) + 4, t.num(k, 0), "end");
      out += '<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      KNOWN.forEach(function (q) {
        out += '<circle r="2.6" ' + ink("fill", DARK) + ' cx="' + t.f2(px(q[1])) + '" cy="' + t.f2(py(q[2])) + '"/>' + text("num", px(q[1]) + 6 * q[3], py(q[2]) + 4, q[0], q[3] > 0 ? "start" : "end");
      });
      out += '<circle r="6" fill="none" stroke-width="2.4" ' + ink("stroke", RED) + ' cx="' + t.f2(px(v.kaw)) + '" cy="' + t.f2(py(v.koc)) + '"/>';
      for (k = 0; k < 3; k++) {                                                            // the pillar of the three shares
        h = (Y0 - Y1) * s[k] / 100;
        y -= h;
        out += '<rect x="340" y="' + t.f2(y) + '" width="44" height="' + t.f2(h) + '" fill="' + INKS[k] + '" fill-opacity="0.55"/>';
        if (s[k] > 7) out += text("num", 390, y + h / 2 + 4, names[k], "start");
      }
      out += '<rect x="340" y="' + Y1 + '" width="44" height="' + (Y0 - Y1) + '" fill="none" stroke-width="1.2" ' + ink("stroke", DARK) + "/>";
      out += text("num", X1, 258, vi ? "log K: không khí so với nước" : "log K, air over water", "end") + text("num", 8, 15, vi ? "log K: carbon của đất so với nước" : "log K, carbon of the soil over water", "start");
      return out + text("num", 362, Y0 + 17, vi ? "các phần" : "shares");
    },
  };
})());
