/* T3, chapter 7: the area for the ethene of a year, for three crops. See figure.yaml. */
chbFigure("cgr-area-for-a-year", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 358, Y0 = 220, Y1 = 34, C = 12.011, HY = 1.008, O = 15.999, TOP = 20;
  var ETHENE = 2 * C + 4 * HY, SUGAR = 12 * C + 22 * HY + 11 * O, STARCH = 6 * C + 10 * HY + 5 * O;
  var CROPS = [
    ["cane", "mía", 75, 0.14 * 4 * ETHENE / SUGAR, "#A08220", ""],
    ["beet", "củ cải đường", 63, 0.18 * 4 * ETHENE / SUGAR, "#6D28D9", "6 4"],
    ["maize", "ngô", 5.8, 0.60 * 2 * ETHENE / STARCH, "#6B7280", "2 3"]
  ];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function area(k, v) { return 1 / (CROPS[k][2] * v.harvest / 100 * CROPS[k][3] * v.part / 100); }
  function sx(x) { return X0 + (X1 - X0) * x / 10; }
  function sy(y) { return Y0 - (Y0 - Y1) * y / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = area(0, v), full = area(0, { harvest: 100, part: 85 });
      return { cane: c, beet: area(1, v), maize: area(2, v), say: Math.abs(c / full - 1) < 1e-9 ? "round" : c > full ? "more" : "less" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', ends = [], key = ["cane", "beet", "maize"];
      for (k = 0; k <= TOP; k += 5) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k) + 4) + '" text-anchor="end">' + k + "</text>";
      }
      for (k = 0; k <= 10; k += 2) out += '<text class="num" x="' + t.f2(sx(k)) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      out += '<text class="lab" x="' + X0 + '" y="20" text-anchor="start">' + (vi ? "diện tích, triệu hecta" : "area in million hectares") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="' + (Y0 + 38) + '" text-anchor="middle">' + (vi ? "triệu tấn ethene trong một năm" : "million tonnes of ethene in a year") + "</text>";
      for (k = 0; k < 3; k++) {
        var h = m[key[k]], x = Math.min(10, TOP / h), dash = CROPS[k][5] ? ";stroke-dasharray:" + CROPS[k][5] : "";
        out += '<path class="path" d="M' + X0 + " " + Y0 + "L" + t.f2(sx(x)) + " " + t.f2(sy(x * h)) + '" style="stroke:' + ink(CROPS[k][4]) + dash + '"/>';
        ends.push({ x: x < 10 ? sx(x) + 6 : X1 + 8, y: x < 10 ? sy(TOP) + 12 : sy(x * h), k: k });
      }
      ends.sort(function (a, b) { return a.y - b.y; });
      for (k = 0; k < 3; k++) {
        if (k > 0 && ends[k].y < ends[k - 1].y + 16) ends[k].y = ends[k - 1].y + 16;
      }
      if (ends[2].y > Y0) { ends[2].y = Y0; if (ends[1].y > Y0 - 16) ends[1].y = Y0 - 16; }
      for (k = 0; k < 3; k++) out += '<text class="lab" x="' + t.f2(ends[k].x) + '" y="' + t.f2(ends[k].y + 4) + '" text-anchor="start" style="fill:' + ink(CROPS[ends[k].k][4]) + '">' + CROPS[ends[k].k][vi ? 1 : 0] + "</text>";
      return out;
    }
  };
})());
