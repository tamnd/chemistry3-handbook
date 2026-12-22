/* F2, chapter 7: 100 g of sugar in 40 to 60 g of water, cooled to a temperature between 0 and 50 degrees. */
chbFigure("cool-the-sugar", (function () {
  var W = 460, H = 270, INK = "#1a1a1a", SUGAR = "#8A5A00", DARK = "#B3935A", LIGHT = "#EDE6D9", HOT = "#B3472F", GRID = "#D5D9DE", M = 100;
  var LIMIT = [179.2, 184.7, 190.5, 197, 203.9, 211.4, 219.5, 228.4, 238.1, 248.7, 260.4];   /* g in 100 g of water, at 0, 5, ... 50 degrees */

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var can = LIMIT[Math.round(v.cold / 5)] * v.water / 100, stays = Math.min(M, can);
      return { stays: stays, out: M - stays, say: stays < M ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, s;
      function X(c) { return 48 + 4.6 * c; }
      function Y(g) { return 226 - (g - 60) * 1.7; }
      function path(p, fill, stroke, w, more) { out.push('<path d="' + p + '" fill="' + fill + '" stroke="' + stroke + '" stroke-width="' + w + '"' + (more || "") + "/>"); }
      function text(a, b, z, anchor, cls) { out.push('<text class="' + (cls || "lab") + '" x="' + f(a) + '" y="' + f(b) + '" text-anchor="' + (anchor || "middle") + '">' + z + "</text>"); }
      for (k = 60; k <= 160; k += 20) {
        path("M" + X(0) + " " + f(Y(k)) + "H" + X(50), "none", GRID, 0.8);
        text(X(0) - 7, Y(k) + 5, String(k), "end", "num");
      }
      for (k = 0; k <= 50; k += 10) text(X(k), 244, String(k), "middle", "num");
      path("M" + X(0) + " " + Y(60) + "H" + X(50) + "M" + X(0) + " " + Y(60) + "V" + Y(160), "none", INK, 1.3);
      text(X(0) - 30, 24, vi ? "g đường tan được" : "g of sugar that can dissolve", "start");
      text(X(50), 262, "°C", "end");
      for (k = 0, s = ""; k <= 10; k++) s += (k ? "L" : "M") + f(X(5 * k)) + " " + f(Y(LIMIT[k] * v.water / 100));
      path(s, "none", SUGAR, 2.4);
      /* the 100 g that are there */
      path("M" + X(0) + " " + Y(M) + "H" + X(50), "none", INK, 1.4, ' stroke-dasharray="6 4"');
      if (m.out > 0) path("M" + f(X(v.cold)) + " " + f(Y(M)) + "V" + f(Y(m.stays)), "none", HOT, 4);
      out.push('<circle cx="' + f(X(v.cold)) + '" cy="' + f(Y(m.stays)) + '" r="5" fill="' + HOT + '"/>');
      /* the bar: what stays below, crystals on top */
      s = 226 - 1.3 * m.stays;
      path("M350 226H410V" + f(s) + "H350Z", DARK, SUGAR, 1.2);
      if (m.out > 0) {
        path("M350 " + f(s) + "H410V96H350Z", LIGHT, SUGAR, 1.2);
        text(380, 87, vi ? "tinh thể" : "crystals");
      }
      text(380, 244, vi ? "đã tan" : "dissolved");
      return out.join("");
    },
  };
})());
