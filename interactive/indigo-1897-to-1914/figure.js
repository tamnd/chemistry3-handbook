/* F6, chapter 10: indigo of the plant in India by season, 1894-95 to 1914-15, land and crop as printed in the official tables
   (data/F6/indigo-trade). The yield and the share of the blue are computed. */
chbFigure("indigo-1897-to-1914", (function () {
  var ROWS = [[1688042, 237494], [1414002, 190924], [1608901, 168673], [1339099, 166812], [1010318, 139320], [1026900, 111890], [990375, 148029], [791190, 112819], [645511, 79207], [706634, 102802], [476900, 58900],
    [383600, 48200], [421200, 65700], [393900, 52300], [283900, 38800], [289100, 39300], [276400, 46000], [266900, 47700], [216800, 39100], [172600, 26800], [148400, 25200]];
  var BLUE = "#1D4ED8", ORANGE = "#B45309", X0 = 52, W = 22.6, Y0 = 170, H = 0.076, Z0 = 262, HC = 0.27;
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function season(y) { return y === 1899 ? "1899-1900" : y + "-" + ("0" + (y + 1) % 100).slice(-2); }
  return {
    view: "0 0 540 306",
    model: function (v) {
      var i = v.year - 1894, r = ROWS[i], up = i > 0 && r[0] > ROWS[i - 1][0];
      return { land: r[0] / 1000, crop: r[1], yield: r[1] * 112 / r[0], blue: 100 * r[1] / ROWS[0][1],
        say: i === 0 ? "first" : v.year === 1896 ? "poor" : v.year === 1897 ? "works" : v.year === 1899 ? "season" : v.year === 1914 ? "last" : up ? "hill" : v.year < 1897 ? "before" : "down" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="306"/>'], here = v.year - 1894, k, x;
      function text(x, y, words, side, bold, hex) { out.push('<text class="lab" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (hex ? ink("fill", hex, "font-size:12px" + (bold ? ";font-weight:bold" : "")) : 'style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '"') + ">" + words + "</text>"); }
      function line(y, faint) { out.push('<line class="line" style="stroke-width:1"' + (faint ? ' opacity="0.22"' : "") + ' x1="' + X0 + '" y1="' + t.f2(y) + '" x2="528" y2="' + t.f2(y) + '"/>'); }
      for (k = 0; k <= 1600; k += 400) { line(Y0 - H * k, k > 0); text(X0 - 6, Y0 - H * k + 4, String(k), "end"); }
      for (k = 0; k <= 200; k += 100) { line(Z0 - HC * k, k > 0); text(X0 - 6, Z0 - HC * k + 4, String(k), "end"); }
      ROWS.forEach(function (r, i) {
        var on = i <= here, now = i === here; x = X0 + W * i + 4;
        [[Y0, H * r[0] / 1000], [Z0, HC * r[1] / 1000]].forEach(function (b) {
          out.push('<rect x="' + t.f2(x) + '" y="' + t.f2(b[0] - b[1]) + '" width="' + (W - 6) + '" height="' + t.f2(b[1]) + '" stroke-width="' + (now ? 2.4 : 0.8) + '" fill="' + BLUE + '" fill-opacity="' + (now ? 0.8 : on ? 0.35 : 0.05) + '" ' + ink("stroke", BLUE) + "/>");
        });
        if (i % 4 === 0) text(x + W / 2 - 3, Z0 + 16, String(1894 + i), "middle");
      });
      x = X0 + W * 3 - 0.5;
      out.push('<line x1="' + x + '" y1="30" x2="' + x + '" y2="' + Z0 + '" stroke-width="1.4" stroke-dasharray="5 4" ' + ink("stroke", ORANGE) + "/>");
      text(x + 5, 40, vi ? "1897: chàm của nhà máy được bán" : "1897: the indigo of the works is sold", "start", false, ORANGE);
      text(X0, 16, vi ? "diện tích, nghìn acre" : "land, thousand acres", "start", true);
      text(X0 + 128, Z0 - HC * 200 - 14, vi ? "sản lượng, nghìn hundredweight" : "crop, thousand hundredweight", "start", true);
      text(528, 16, (vi ? "niên vụ " : "season ") + season(v.year), "end", true);
      text(290, Z0 + 34, vi ? "năm bắt đầu niên vụ" : "year in which the season begins", "middle");
      return out.join("");
    }
  };
})());
