/* T4, chapter 13: the cost of a tonne of ammonia by two routes; see figure.yaml. */
chbFigure("twn-price-turns-a-route", (function () {
  var W = 440, H = 290, L = 42, R = 430, FOOT = 238, TOP = 44, WATER = "#1D4ED8", GAS = "#925F00", GREEN = 8.877928483353886, ROUTE = 1.5358227185482467;
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  function X(p) { return L + (R - L) * p / 250; }
  function Y(k) { return FOOT - (FOOT - TOP) * k / 1000; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gas = 400 + ROUTE * v.p, water = 250 + GREEN * v.e, turn = (water - 400) / ROUTE;
      return { gas: gas, water: water, turn: Math.max(0, turn), say: turn <= 0 ? "always" : gas >= water ? "water" : "gas" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(v.p);
      out += text(8, 18, vi ? "euro cho một tấn ammonia" : "euros for a tonne of ammonia", "start");
      out += box(270, 9, 11, 11, WATER) + text(286, 19, vi ? "từ nước" : "from water", "start") + box(270, 25, 11, 11, GAS) + text(286, 35, vi ? "từ khí" : "from gas", "start");
      [0, 200, 400, 600, 800, 1000].forEach(function (k) { out += '<line class="grid" x1="' + L + '" y1="' + Y(k).toFixed(1) + '" x2="' + R + '" y2="' + Y(k).toFixed(1) + '"/>' + text(L - 6, Y(k) + 4, String(k), "end"); });
      [0, 50, 100, 150, 200, 250].forEach(function (p) { out += text(p === 250 ? R - 10 : X(p), FOOT + 16, String(p)); });
      out += '<line x1="' + X(0) + '" y1="' + Y(400).toFixed(1) + '" x2="' + X(250) + '" y2="' + Y(400 + 250 * ROUTE).toFixed(1) + '" stroke="' + GAS + '" stroke-width="2.4"/>';
      out += '<line x1="' + X(0) + '" y1="' + Y(m.water).toFixed(1) + '" x2="' + X(250) + '" y2="' + Y(m.water).toFixed(1) + '" stroke="' + WATER + '" stroke-width="2.4"/>';
      out += '<line class="ref" x1="' + x.toFixed(1) + '" y1="' + FOOT + '" x2="' + x.toFixed(1) + '" y2="' + TOP + '"/>';
      out += '<circle cx="' + x.toFixed(1) + '" cy="' + Y(m.gas).toFixed(1) + '" r="5.5" fill="' + GAS + '"/><circle cx="' + x.toFixed(1) + '" cy="' + Y(m.water).toFixed(1) + '" r="5.5" fill="' + WATER + '"/>';
      if (m.turn > 0 && m.turn <= 250) out += box(X(m.turn) - 4, Y(m.water) - 4, 8, 8, "none", 'class="ref" stroke-width="2"');
      return out + text((L + R) / 2, FOOT + 38, vi ? "euro cho một tấn carbon dioxide" : "euros for a tonne of carbon dioxide");
    },
  };
})());
