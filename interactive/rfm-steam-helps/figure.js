/* T4, chapter 3: methane and steam at equilibrium, reforming and shift together; see figure.yaml. */
chbFigure("rfm-steam-helps", (function () {
  var W = 460, H = 290, MAIN = "#B45309", X0 = 50, X1 = 440, Y0 = 246, Y1 = 40, R = 8.314462618, T0 = 298.15;
  /* The Shomate equation of the NIST WebBook: (up to this temperature in K, A, B, C, D, E). */
  var H2 = [[1000, 33.066178, -11.363417, 11.432816, -2.772874, -0.158558], [2500, 18.563083, 12.257357, -2.859786, 0.268238, 1.977990]];
  var CO = [[1300, 25.56759, 6.096130, 4.054656, -2.671301, 0.131021]], CO2 = [[1200, 24.99735, 55.18696, -33.69137, 7.948387, -0.136638], [6000, 58.16639, 2.720074, -0.492289, 0.038844, -6.447293]];
  var CH4 = [[1300, -0.703029, 108.4773, -42.52157, 5.862788, 0.678565]], H2O = [[1700, 30.092, 6.832514, 6.793435, -2.53448, 0.082139]];
  function warmed(rows, k) {
    var low = T0, heat = 0, gain = 0, i, p, u, v, high;
    for (i = 0; i < rows.length && low < k; i++) {
      p = rows[i]; high = Math.min(p[0], k); u = low / 1000; v = high / 1000;
      heat += 1000 * (p[1] * (v - u) + p[2] * (v * v - u * u) / 2 + p[3] * (v * v * v - u * u * u) / 3 + p[4] * (v * v * v * v - u * u * u * u) / 4 - p[5] * (1 / v - 1 / u));
      gain += p[1] * Math.log(v / u) + p[2] * (v - u) + p[3] * (v * v - u * u) / 2 + p[4] * (v * v * v - u * u * u) / 3 - p[5] * (1 / (v * v) - 1 / (u * u)) / 2;
      low = high;
    }
    return [heat, gain];
  }
  function constant(h, s, parts, k) {
    parts.forEach(function (q) { var w = warmed(q[1], k); h += q[0] * w[0]; s += q[0] * w[1]; });
    return Math.exp(-(h - k * s) / (R * k));
  }
  function root(f, a, b) {
    var up = f(a) > 0, i, c;
    for (i = 0; i < 100; i++) { c = (a + b) / 2; if ((f(c) > 0) === up) a = c; else b = c; }
    return (a + b) / 2;
  }
  function constants(celsius) {
    var k = celsius + 273.15;
    return [constant(206110, 214.63, [[1, CO], [3, H2], [-1, CH4], [-1, H2O]], k), constant(-41170, -42.07, [[1, CO2], [1, H2], [-1, CO], [-1, H2O]], k)];
  }
  function gas(steam, k, bar) {
    function shifted(x) { return root(function (z) { return z * (3 * x + z) - k[1] * (x - z) * (steam - x - z); }, 0, Math.min(x, steam - x)); }
    var x = root(function (x) { var z = shifted(x), n = 1 + steam + 2 * x; return (x - z) * Math.pow(3 * x + z, 3) * bar * bar - k[0] * (1 - x) * (steam - x - z) * n * n; }, 1e-9, 1 - 1e-9);
    return [x, shifted(x)];
  }
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function X(s) { return X0 + (X1 - X0) * (s - 1) / 4; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 100; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gas(v.steam, constants(v.celsius), v.bar);
      return { share: 100 * g[0], hydrogen: 3 * g[0] + g[1], monoxide: 100 * (g[0] - g[1]), say: v.steam < 2 ? "soot" : v.steam > 4 ? "dear" : "usual" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k = constants(v.celsius), points = [], i, s, low = m.share < 50;
      out += text(10, 20, vi ? "methane đã phản ứng, %" : "methane that has reacted, %", "start") + text(X1, 20, v.celsius + " °C, " + v.bar + " bar", "end", MAIN);
      [0, 20, 40, 60, 80, 100].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:" + (p ? 0.2 : 1)) + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      out += line(X0, Y1, X0, Y0);
      [1, 2, 3, 4, 5].forEach(function (n) { out += line(X(n), Y0, X(n), Y0 + 4) + text(X(n), Y0 + 17, String(n)); });
      for (i = 0; i <= 32; i++) { s = 1 + i / 8; points.push(X(s).toFixed(1) + " " + Y(100 * gas(s, k, v.bar)[0]).toFixed(1)); }
      out += '<path d="M' + points.join(" L") + '" fill="none" stroke="' + MAIN + '" stroke-width="2.4"/>';
      out += line(X(v.steam), Y0, X(v.steam), Y(m.share), "stroke-dasharray:3 3;stroke-opacity:0.6") + '<circle cx="' + X(v.steam).toFixed(1) + '" cy="' + Y(m.share).toFixed(1) + '" r="5" fill="' + MAIN + '"/>';
      out += text(Math.min(Math.max(X(v.steam) + 10, X0 + 10), X1 - 30), Y(m.share) + (low ? -14 : 24), m.share.toFixed(0) + " %", "start", MAIN);
      return out + text((X0 + X1) / 2, Y0 + 35, vi ? "mol hơi nước cho một mol methane, S/C" : "moles of steam for one mole of methane, S/C");
    },
  };
})());
