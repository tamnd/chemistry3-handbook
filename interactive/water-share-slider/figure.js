/* O3, chapter 10: nine liquids from water to ethanol, and how long one cation lives in each. See figure.yaml. */
chbFigure("water-share-slider", (function () {
  var W = 460, H = 262, X0 = 58, X1 = 300, Y0 = 210, Y1 = 34, BLUE = "#1D4ED8", BROWN = "#B45309", TEAL = "#0F6868", GREY = "#6B7280";
  var MIX = [[0, 5.2, 0.89], [10, 5.38, 0.91], [20, 5.54, 0.94], [40, 5.81, 0.9], [50, 5.96, 0.89], [60, 6.28, 0.87], [80, 6.68, 0.85], [90, 7.03, 0.86], [100, 7.44, 0.9]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function life(a) { return 1000 * Math.LN2 / Math.pow(10, a[2] * (a[1] - 4.72)); }
  function px(p) { return X0 + (X1 - X0) * p / 100; }
  function py(ms) { return Y0 - (Y0 - Y1) * Math.log(ms) / Math.LN10 / 3; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var a = MIX[v.mix - 1]; return { n: a[1], s: a[2], life: life(a), say: v.mix === 1 ? "water" : v.mix === 9 ? "ethanol" : "mixed" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = MIX[v.mix - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, h = 150, wet = h * (100 - a[0]) / 100;
      out.push(line(X0, Y0, X1 + 8, Y0), line(X0, Y0, X0, Y1 - 8));
      for (k = 0; k <= 100; k += 20) out.push(line(px(k), Y0, px(k), Y0 + 4), text("num", px(k), Y0 + 17, String(k)));
      ["1 ms", "10 ms", t.num(0.1, 1) + " s", "1 s"].forEach(function (s, i) { var y = py(Math.pow(10, i)); out.push(line(X0 - 4, y, X0, y), text("num", X0 - 8, y + 4, s, "end")); });
      out.push('<polyline fill="none" stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", GREY) + ' points="' + MIX.map(function (b) { return t.f2(px(b[0])) + "," + t.f2(py(life(b))); }).join(" ") + '"/>');
      MIX.forEach(function (b, i) { out.push('<circle r="' + (i === v.mix - 1 ? 7 : 4.5) + '" cx="' + t.f2(px(b[0])) + '" cy="' + t.f2(py(life(b))) + '" ' + ink("fill", i === v.mix - 1 ? BROWN : BLUE) + "/>"); });
      out.push(text("lab", 12, 16, vi ? "thời gian bán huỷ của cation" : "half-life of the cation", "start"), text("lab", (X0 + X1) / 2, 250, vi ? "ethanol theo thể tích, %" : "ethanol by volume, %"));
      out.push('<rect x="346" width="68" y="' + (Y0 - wet).toFixed(1) + '" height="' + wet.toFixed(1) + '" fill="' + BLUE + '" fill-opacity="0.25"/><rect x="346" width="68" y="' + (Y0 - h) + '" height="' +
        (h - wet).toFixed(1) + '" fill="' + TEAL + '" fill-opacity="0.35"/><path class="axis" fill="none" d="M346 ' + (Y0 - h - 14) + "V" + Y0 + "H414V" + (Y0 - h - 14) + '"/>');
      if (wet > 24) out.push(text("num", 380, Y0 - wet / 2 + 4, vi ? "nước" : "water"));
      if (h - wet > 24) out.push(text("num", 380, Y0 - h + (h - wet) / 2 + 4, "ethanol"));
      out.push(text("lab", 380, 36, a[0] === 0 ? (vi ? "nước" : "water") : a[0] === 100 ? "ethanol" : vi ? "ethanol " + a[0] + " %" : a[0] + " % ethanol"));
      out.push(text("num", 380, Y0 + 17, vi ? "trước khi trộn" : "before mixing"));
      return out.join("");
    },
  };
})());
