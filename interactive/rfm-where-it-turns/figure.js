/* T4, chapter 3: the line of the Gibbs energy against the temperature, from the heat and the entropy; see figure.yaml. */
chbFigure("rfm-where-it-turns", (function () {
  var W = 460, H = 290, YES = "#2B8A3E", NO = "#C2255C", X0 = 56, X1 = 440, Y0 = 250, Y1 = 40, TOP = 300, END = 1200;
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(c) { return X0 + (X1 - X0) * c / END; }
  function Y(g) { return (Y0 + Y1) / 2 - (Y0 - Y1) / 2 * g / TOP; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.heat, s = v.entropy, say = h * s > 0 ? (h > 0 ? "hot" : "cold") : h === 0 && s === 0 ? "even" : h <= 0 && s >= 0 ? "always" : "never";
      return { cool: h - 298.15 * s / 1000, hot: h - 1273.15 * s / 1000, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, n = 120, c, d, a, b, turn = null, x;
      function gibbs(k) { return v.heat - (k + 273.15) * v.entropy / 1000; }
      out += text(X0 - 40, 20, vi ? "ΔG°, kJ/mol" : "ΔG°, kJ/mol", "start");
      [-300, -200, -100, 0, 100, 200, 300].forEach(function (g) { out += line(X0, Y(g), X1, Y(g), g === 0 ? "stroke-width:1.6" : "stroke-opacity:0.2") + text(X0 - 6, Y(g) + 4, String(g).replace("-", "−"), "end"); });
      out += line(X0, Y1, X0, Y0);
      [0, 200, 400, 600, 800, 1000, 1200].forEach(function (k) { out += line(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 17, String(k)); });
      out += text((X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ, °C" : "temperature, °C");
      for (i = 0; i < n; i++) {
        c = END * i / n; d = END * (i + 1) / n; a = gibbs(c); b = gibbs(d);
        if (Math.max(Math.abs(a), Math.abs(b)) > TOP) continue;
        out += '<line x1="' + X(c).toFixed(1) + '" y1="' + Y(a).toFixed(1) + '" x2="' + X(d).toFixed(1) + '" y2="' + Y(b).toFixed(1) + '" stroke="' + ((a + b) / 2 <= 0 ? YES : NO) + '" stroke-width="3"/>';
      }
      if (v.heat * v.entropy > 0) turn = 1000 * v.heat / v.entropy - 273.15;
      if (turn !== null && turn >= 0 && turn <= END) {
        x = X(turn);
        out += '<circle cx="' + x.toFixed(1) + '" cy="' + Y(0).toFixed(1) + '" r="5.5" fill="none" class="axis" stroke-width="2"/>';
      }
      if (turn !== null) out += text(X1, 20, (vi ? "nhiệt độ đảo chiều " : "turning temperature ") + turn.toFixed(0).replace("-", "−") + " °C", "end");
      return out + text(X1 - 4, Y1 + 14, vi ? "chất đầu thắng" : "what goes in wins", "end", NO) + text(X1 - 4, Y0 - 6, vi ? "sản phẩm thắng" : "the products win", "end", YES);
    },
  };
})());
