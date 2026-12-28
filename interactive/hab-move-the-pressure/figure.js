/* T4, chapter 4: ammonia at equilibrium against the temperature, with the table of 1923; see figure.yaml. */
chbFigure("hab-move-the-pressure", (function () {
  var W = 460, H = 290, MAIN = "#1864AB", OLD = "#495057", X0 = 46, X1 = 440, Y0 = 246, Y1 = 40;
  /* Larson and Dodge 1923, percent of ammonia at 10, 30, 50 and 100 atm (data/P2/larson-dodge-1923). */
  var SEEN = {"10": [[325, 10.38], [350, 7.35], [375, 5.25], [400, 3.85], [425, 2.8], [450, 2.04], [475, 1.61], [500, 1.2]], "30": [[350, 17.8], [375, 13.35], [400, 10.09], [425, 7.59], [450, 5.8], [475, 4.53], [500, 3.48]], "50": [[350, 25.11], [375, 19.44], [400, 15.11], [425, 11.71], [450, 9.17], [475, 7.13], [500, 5.58]], "100": [[375, 30.95], [400, 24.91], [425, 20.23], [450, 16.35], [475, 12.98], [500, 10.4]]};
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  /* K of one mole of ammonia, with heat capacities that stay at their value at 25 °C (figs/T4/_t4_numbers.py). */
  function K(c) { var k = c + 273.15, a = 298.15, d = 35.06 - 0.5 * 29.12 - 1.5 * 28.82, h = -46110 + d * (k - a), s = 192.45 - 0.5 * 191.61 - 1.5 * 130.68 + d * Math.log(k / a); return Math.exp(-(h - k * s) / (8.314462618 * k)); }
  function part(c, atm) { var q = Math.sqrt(27) / 16 * K(c) * atm * 1.01325; return 100 * (2 * q + 1 - Math.sqrt(4 * q + 1)) / (2 * q); }
  function X(c) { return X0 + (X1 - X0) * (c - 300) / 300; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 70; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { share: part(v.celsius, v.atm), k: K(v.celsius), say: v.celsius < 400 ? "cold" : v.celsius <= 500 ? "work" : "hot" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', path = [], c;
      out += text(8, 20, vi ? "ammonia khi cân bằng, %" : "ammonia at equilibrium, %", "start") + text(X1, 20, v.celsius + " °C, " + v.atm + " atm", "end", MAIN);
      [0, 10, 20, 30, 40, 50, 60, 70].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:" + (p ? 0.2 : 1)) + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      out += line(X0, Y1, X0, Y0);
      [300, 350, 400, 450, 500, 550, 600].forEach(function (n) { out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 17, String(n)); });
      Object.keys(SEEN).forEach(function (p) { SEEN[p].forEach(function (d) { out += '<circle cx="' + X(d[0]).toFixed(1) + '" cy="' + Y(d[1]).toFixed(1) + '" r="3" fill="' + OLD + '" fill-opacity="' + (Number(p) === v.atm ? 1 : 0.35) + '"/>'; }); });
      for (c = 300; c <= 600; c += 5) path.push(X(c).toFixed(1) + " " + Y(part(c, v.atm)).toFixed(1));
      out += '<path d="M' + path.join(" L") + '" fill="none" stroke="' + MAIN + '" stroke-width="2.4"/>';
      out += line(X(v.celsius), Y0, X(v.celsius), Y(m.share), "stroke-dasharray:3 3;stroke-opacity:0.6") + '<circle cx="' + X(v.celsius).toFixed(1) + '" cy="' + Y(m.share).toFixed(1) + '" r="5.5" fill="' + MAIN + '"/>';
      out += '<circle cx="' + (X1 - 6) + '" cy="52" r="3" fill="' + OLD + '"/>' + text(X1 - 14, 56, vi ? "đo năm 1923: 10, 30, 50, 100 atm" : "measured in 1923: 10, 30, 50, 100 atm", "end", OLD);
      return out + text((X0 + X1) / 2, Y0 + 35, vi ? "nhiệt độ, °C; đường cong: mô hình khí lý tưởng" : "temperature, °C; the curve is a model for ideal gases");
    },
  };
})());
