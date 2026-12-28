/* T4, chapter 5: harvest against fertilizer on a model field, a curve that bends; see figure.yaml. */
chbFigure("ost-use-on-a-field", (function () {
  var W = 440, H = 290, L = 40, R = 432, FOOT = 238, TOP = 40, HARVEST = "#2F7D32", REST = "#925F00", A = 90, B = 130;
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  function X(n) { return L + (R - L) * n / 300; }
  function Y(h) { return FOOT - (FOOT - TOP) * h / 300; }
  function grown(n, soil) { return soil + A * (1 - Math.exp(-n / B)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = grown(v.given, v.soil), use = 100 * h / v.given, left = v.given - h;
      return { harvest: h, use: use, next: 10 * A / B * Math.exp(-v.given / B), left: left, say: left < 0 ? "soil" : use >= 60 ? "fair" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', path = [], n, x = X(v.given);
      out += text(8, 20, vi ? "nitơ, kg mỗi hecta" : "nitrogen, kg per hectare", "start");
      out += box(196, 11, 11, 11, HARVEST) + text(212, 21, vi ? "thu hoạch" : "harvest", "start") + box(318, 11, 11, 11, REST) + text(334, 21, vi ? "còn thừa" : "left over", "start");
      [0, 50, 100, 150, 200, 250, 300].forEach(function (p) {
        out += '<line class="grid" x1="' + L + '" y1="' + Y(p).toFixed(1) + '" x2="' + R + '" y2="' + Y(p).toFixed(1) + '"/>' + text(L - 6, Y(p) + 4, String(p), "end");
        out += text(p === 300 ? R - 10 : X(p), FOOT + 16, String(p));
      });
      for (n = 0; n <= 60; n++) path.push(X(5 * n).toFixed(1) + " " + Y(grown(5 * n, v.soil)).toFixed(1));
      out += '<path class="ref" d="M' + X(0) + " " + Y(0) + "L" + X(300) + " " + Y(300) + '"/>';
      out += '<path d="M' + path.join("L") + '" fill="none" stroke="' + HARVEST + '" stroke-width="2.6"/>';
      if (m.left > 0) out += box(x - 4, Y(v.given), 8, Y(m.harvest) - Y(v.given), REST, 'fill-opacity="0.75"');
      out += box(x - 4, Y(m.harvest), 8, FOOT - Y(m.harvest), HARVEST, 'fill-opacity="0.75"');
      return out + text((L + R) / 2, FOOT + 36, vi ? "phân bón, kg nitơ mỗi hecta" : "fertilizer, kg of nitrogen per hectare");
    },
  };
})());
