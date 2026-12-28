/* T4, chapter 13: a tonne of ammonia from water against the carbon of the current; see figure.yaml. */
chbFigure("twn-set-the-current", (function () {
  var W = 440, H = 290, L = 34, R = 430, FOOT = 238, TOP = 44, WATER = "#1D4ED8", GAS = "#925F00", GREEN = 8.877928483353886, ROUTE = 1.5358227185482467;
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  function X(g) { return L + (R - L) * g / 700; }
  function Y(t) { return FOOT - (FOOT - TOP) * t / 7; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var w = GREEN * v.g / 1000, d = w - ROUTE; return { water: w, more: d, say: Math.abs(d) < 0.1 ? "same" : d < 0 ? "less" : "more" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(v.g);
      out += text(8, 18, vi ? "tấn carbon dioxide cho 1 tấn ammonia" : "t of carbon dioxide for 1 t of ammonia", "start");
      out += box(300, 9, 11, 11, WATER) + text(316, 19, vi ? "từ nước" : "from water", "start") + box(300, 25, 11, 11, GAS) + text(316, 35, vi ? "từ khí" : "from gas", "start");
      [0, 1, 2, 3, 4, 5, 6, 7].forEach(function (p) { out += '<line class="grid" x1="' + L + '" y1="' + Y(p).toFixed(1) + '" x2="' + R + '" y2="' + Y(p).toFixed(1) + '"/>' + text(L - 6, Y(p) + 4, String(p), "end"); });
      [0, 100, 200, 300, 400, 500, 600, 700].forEach(function (p) { out += text(p === 700 ? R - 10 : X(p), FOOT + 16, String(p)); });
      out += '<line x1="' + X(0) + '" y1="' + Y(ROUTE).toFixed(1) + '" x2="' + X(700) + '" y2="' + Y(ROUTE).toFixed(1) + '" stroke="' + GAS + '" stroke-width="2.4"/>';
      out += '<line x1="' + X(0) + '" y1="' + Y(0) + '" x2="' + X(700) + '" y2="' + Y(0.7 * GREEN).toFixed(1) + '" stroke="' + WATER + '" stroke-width="2.4"/>';
      out += '<line class="ref" x1="' + x.toFixed(1) + '" y1="' + FOOT + '" x2="' + x.toFixed(1) + '" y2="' + TOP + '"/>';
      out += box(x - 4, Y(ROUTE) - 4, 8, 8, GAS) + '<circle cx="' + x.toFixed(1) + '" cy="' + Y(m.water).toFixed(1) + '" r="5.5" fill="' + WATER + '"/>';
      return out + text((L + R) / 2, FOOT + 38, vi ? "g carbon dioxide cho 1 kWh điện" : "g of carbon dioxide for 1 kWh of electricity");
    },
  };
})());
