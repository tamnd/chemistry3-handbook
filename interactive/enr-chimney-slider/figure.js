/* T1, chapter 9: what warm smoke takes away, for each reading of oxygen and of temperature; see figure.yaml. */
chbFigure("enr-chimney-slider", (function () {
  var W = 460, H = 280, HEAT = "#C92A2A", OUT = "#8F5B00", X0 = 304, X1 = 440, Y0 = 226, Y1 = 46, TOP = 100, TALL = 120;
  /* The heat to warm one mole from 25 degrees Celsius, in kJ: the equation of Shomate, with the numbers of the NIST WebBook. */
  var LOW = 802.31, CO2 = [24.99735, 55.18696, -33.69137, 7.948387, -0.136638], H2O = [30.092, 6.832514, 6.793435, -2.53448, 0.082139];
  var N2 = [28.98641, 1.853978, -9.647459, 16.63537, 0.000117], N2HOT = [19.50583, 19.88705, -8.598535, 1.369784, 0.527601], O2 = [31.32234, -20.23531, 57.86644, -36.50624, -0.007374];
  function f(p, k) { var t = k / 1000; return p[0] * t + p[1] * t * t / 2 + p[2] * t * t * t / 3 + p[3] * t * t * t * t / 4 - p[4] / t; }
  function warm(p, k) { return f(p, k) - f(p, 298.15); }
  function loss(e, celsius) {
    var k = celsius + 273.15, n2 = k <= 500 ? warm(N2, k) : warm(N2, 500) + f(N2HOT, k) - f(N2HOT, 500);
    return 100 * (warm(CO2, k) + 2 * warm(H2O, k) + 2 * e * warm(O2, k) + 2 * (1 + e) * 79 / 21 * n2) / LOW;
  }
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function area(x, y, w, h, colour, share) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + colour + '" fill-opacity="' + share + '"/>'; }
  function X(t) { return X0 + (X1 - X0) * t / 250; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 16; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = v.oxygen / 100, e = 179 / 200 * y / (0.21 - y), gone = loss(e, v.smoke);
      return { excess: 100 * e, loss: gone, water: 99 - gone, say: v.oxygen < 3 ? "little" : gone > 8 ? "much" : "usual" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', wide = TALL * m.loss / 100, e = m.excess / 100, points = [], i;
      function num(x, d) { var s = x.toFixed(d); return vi ? s.replace(".", ",") : s; }
      /* Left: the bands. The heat of the gas comes in, the smoke takes its part up, the walls lose 1, the water gets the rest. */
      out += line(80, 76, 172, 76) + line(80, 76, 80, 244) + line(172, 76, 172, 244) + line(80, 244, 172, 244);
      out += area(8, TOP, 92, TALL, HEAT, 0.4) + area(100, TOP + wide, 144, TALL * m.water / 100, HEAT, 0.4);
      out += area(100, TOP, 36, wide, OUT, 0.6) + area(136 - wide, 50, wide, TOP - 50, OUT, 0.6);
      out += '<path d="M100 219.4 L126 219.4 L126 252" class="axis" fill="none"/>' + text(134, 262, vi ? "qua thành nồi 1" : "walls 1", "start");
      out += text(vi ? 43 : 50, 156, vi ? "khí đốt 100" : "gas 100") + text(208, 162, vi ? "nước" : "water") + text(208, 178, num(m.water, 1));
      out += text(126, 40, (vi ? "khói " : "smoke ") + num(m.loss, 1), "middle", OUT) + text(8, 18, vi ? "% của nhiệt trị thấp" : "% of the lower value", "start");
      /* Right: the loss against the temperature of the smoke, for this reading of oxygen. */
      out += text(X0 - 24, 18, vi ? "khói mang đi, %" : "smoke takes, %", "start") + line(X0, Y1 - 10, X0, Y0) + line(X0, Y0, X1 + 8, Y0);
      [0, 4, 8, 12, 16].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:0.2") + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      [0, 100, 200].forEach(function (k) { out += line(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 18, String(k)); });
      for (i = 25; i <= 250; i += 9) points.push(X(i).toFixed(1) + " " + Y(loss(e, i)).toFixed(1));
      out += '<path d="M' + points.join(" L") + '" fill="none" stroke="' + OUT + '" stroke-width="2.4"/>';
      out += line(X(v.smoke), Y0, X(v.smoke), Y(m.loss), "stroke-dasharray:3 3;stroke-opacity:0.6") + '<circle cx="' + X(v.smoke).toFixed(1) + '" cy="' + Y(m.loss).toFixed(1) + '" r="5" fill="' + OUT + '"/>';
      return out + text((X0 + X1) / 2, Y0 + 38, vi ? "nhiệt độ khói, °C" : "temperature of the smoke, °C");
    },
  };
})());
