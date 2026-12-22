/* F2, chapter 7: 1.915 g of benzoic acid with 3 g of mother liquor, washed 0 to 6 times with cold or warm water. */
chbFigure("wash-or-lose", (function () {
  var W = 460, H = 270, INK = "#1a1a1a", DIRT = "#4A3A20", ACID = "#B3472F", LIGHT = "#E8C9C1", GRID = "#D5D9DE", MASS = 1.915, FILM = 3;
  var LIMIT = [0.170, 0.210, 0.290, 0.410, 0.555, 0.775, 1.155];   /* g in 100 g of water, at 0, 10, ... 60 degrees */

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var takes = LIMIT[Math.round(v.warm / 10)] * v.wash / 100, lost = Math.min(MASS, v.times * takes), dirt = 100;
      for (var k = 0; k < v.times; k++) dirt *= FILM / (FILM + v.wash);
      return { dirt: dirt, kept: 100 * (1 - lost / MASS), lost: lost, say: v.times === 0 ? "wet" : (dirt > 3 ? "more" : (100 * lost / MASS > 6 ? "dear" : "good")) };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s, n, d, p;
      var takes = LIMIT[Math.round(v.warm / 10)] * v.wash / 100;
      function Y(q) { return 220 - 1.7 * q; }
      function path(q, fill, stroke, w, more) { out.push('<path d="' + q + '" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + w + '"' + (more || "") + "/>"); }
      function text(a, b, z, anchor, cls) { out.push('<text class="' + (cls || "lab") + '" x="' + f(a) + '" y="' + f(b) + '" text-anchor="' + (anchor || "middle") + '">' + z + "</text>"); }
      [[48, vi ? "% chất bẩn còn lại" : "% of the dirt left", DIRT], [276, vi ? "% sản phẩm còn lại" : "% of the product left", ACID]].forEach(function (side, i) {
        var x0 = side[0];
        for (k = 0; k <= 100; k += 20) {
          path("M" + x0 + " " + f(Y(k)) + "H" + (x0 + 168), "none", GRID, 0.8);
          text(x0 - 7, Y(k) + 5, String(k), "end", "num");
        }
        for (n = 0; n <= 6; n++) {
          for (k = 0, d = 100; k < n; k++) d *= FILM / (FILM + v.wash);
          p = i ? 100 * (1 - Math.min(MASS, n * takes) / MASS) : d;
          s = x0 + 6 + 23 * n;
          if (p > 0) path("M" + f(s) + " 220H" + f(s + 17) + "V" + f(Y(p)) + "H" + f(s) + "Z", n === v.times ? side[2] : LIGHT, side[2], n === v.times ? 1.4 : 0.6);
          text(s + 8.5, 238, String(n), "middle", "num");
        }
        path("M" + x0 + " 220H" + (x0 + 168) + "M" + x0 + " 220V" + Y(100), "none", INK, 1.3);
        text(x0 - 26, 26, side[1], "start");
        text(x0 + 168, 260, vi ? "số lần rửa" : "washes", "end");
      });
      return out.join("");
    },
  };
})());
