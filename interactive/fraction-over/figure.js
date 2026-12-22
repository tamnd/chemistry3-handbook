/* P2, chapter 7: the part f = exp(-Ea/RT) on a log axis against the barrier. The line is straight and turns about the
   point (0, 1) when the temperature changes. Two dots mark the two barriers; the height between them is the factor. */
chbFigure("fraction-over", (function () {
  var W = 400, H = 240, GAS = 8.31446261815324e-3, ZERO = 273.15;           // kJ/(mol K)
  var X0 = 48, X1 = 330, Y0 = 194, Y1 = 26, LOW = -20;

  function X(e) { return X0 + (X1 - X0) * e / 100; }
  function Y(p) { return Y1 + (Y0 - Y1) * p / LOW; }                       // p is the power of ten
  function power(ea, temp) { return -ea / (GAS * (temp + ZERO)) / Math.LN10; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function ten(k) { return '10<tspan dy="-4" font-size="8">' + (k < 0 ? "\u2212" : "") + Math.abs(k) + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { power: power(v.low, v.temp) - power(v.old, v.temp), old: v.old, low: v.low, temp: v.temp,
        say: v.old === v.low ? "same" : v.old === 80 && v.low === 50 && v.temp === 25 ? "start" : v.temp >= 400 ? "hot" : "middle" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      [0, -5, -10, -15, -20].forEach(function (p) { out.push(line("grid", X0, Y(p), X1, Y(p)), text("num", X0 - 6, Y(p) + 3.5, p ? ten(p) : "1", "end")); });
      out.push(line("axis", X0, Y0, X1 + 8, Y0), line("axis", X0, Y0, X0, Y1 - 10));
      [0, 25, 50, 75, 100].forEach(function (e) { out.push(line("tick", X(e), Y0, X(e), Y0 + 4), text("num", X(e), Y0 + 15, e)); });
      out.push(text("lab", X1 + 8, Y0 + 33, (vi ? "hàng rào " : "barrier ") + '<tspan class="it">E</tspan><tspan dy="3" font-size="8">a</tspan><tspan dy="-3">&#160;(kJ/mol)</tspan>', "end"));
      out.push(text("it", X0 + 7, Y1 - 8, "f", "start"));

      // the line of 25 °C stays faint for comparison, and the line of the chosen temperature
      var cold = power(1, 25), now = power(1, v.temp), end = Math.min(100, LOW / now), endc = Math.min(100, LOW / cold);
      out.push(line("ref", X0, Y1, X(endc), Y(cold * endc)), line("path", X0, Y1, X(end), Y(now * end)));
      out.push(text("lab", X(100) + 8, Y(now * 100) + 4, v.temp + " °C", "start"));
      if (Math.abs(now * 100 - cold * 100) > 2) out.push(text("num", X(100) + 8, Y(cold * 100) + 4, "25 °C", "start"));

      // the two dots and the height between them
      var a = Y(now * v.low), b = Y(now * v.old), x = X(v.old);
      out.push(line("ref", X(v.low), a, x, a), line("path", x, a, x, b));
      out.push('<circle class="dot-a" cx="' + t.f2(X(v.low)) + '" cy="' + t.f2(a) + '" r="4.5"/>', '<circle class="dot-a" cx="' + t.f2(x) + '" cy="' + t.f2(b) + '" r="4.5"/>');
      out.push(text("lab", X(v.low) + 5, a - 8, vi ? "có xúc tác" : "catalyst", "start"));
      out.push(text("lab", b + 17 > Y0 - 4 ? x - 14 : x - 6, Math.min(b + 17, Y0 - 4), vi ? "không có" : "without", "end"));
      if (m.power > 0) {
        var p = Math.floor(m.power + 1e-9), f = Math.pow(10, m.power - p);
        out.push(text("lab", x + 7, (a + b) / 2 + 4, "× " + (p < 3 ? t.num(Math.pow(10, m.power), 0) : t.num(f, 1) + " × " + ten(p)), "start"));
      }
      return out.join("");
    },
  };
})());
