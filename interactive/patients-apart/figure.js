/* F3, chapter 8: ten patients with two drugs, on the left as two lists and on the right with a line for each patient. */
chbFigure("patients-apart", (function () {
  var W = 400, H = 210, AIR = "#4C7391", MADE = "#B3471B", GAP = "#5B3E8C", Y0 = 188, Y1 = 8, LOW = -3, HIGH = 7.5;
  var ONE = [0.7, -1.6, -0.2, -1.2, -0.1, 3.4, 3.7, 0.8, 0.0, 2.0], TWO = [1.9, 0.8, 1.1, 0.1, -0.1, 4.4, 5.5, 1.6, 4.6, 3.4];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function sum(a) { return a.reduce(function (p, q) { return p + q; }, 0); }
  function mean(a) { return sum(a) / a.length; }
  function square(a) { var m = mean(a); return sum(a.map(function (x) { return (x - m) * (x - m); })) / (a.length - 1); }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, hex, width, more) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>';
  }
  function dot(x, y, r, hex) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var own = ONE.map(function (x, i) { return (x + TWO[i]) / 2; }), all = mean(own);
      function moved(list) { return list.map(function (x, i) { return x - (1 - v.apart / 100) * (own[i] - all); }); }
      var a = moved(ONE), b = moved(TWO), d = TWO.map(function (x, i) { return x - ONE[i]; }), t = mean(d) / Math.sqrt((square(a) + square(b)) / 10);
      return { a: a, b: b, lists: round(t, 10), pairs: round(mean(d) / Math.sqrt(square(d) / 10), 10),
        say: v.apart === 0 ? "same" : v.apart === 100 ? "real" : t > 2.1 ? "both" : "pairs" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push('<line class="axis" x1="36" y1="' + Y0 + '" x2="36" y2="' + Y1 + '"/>');
      for (k = -2; k <= 6; k += 2) out.push('<line class="tick" x1="31" y1="' + t.f2(Y(k)) + '" x2="36" y2="' + t.f2(Y(k)) + '"/>', text("num", 27, Y(k) + 4, t.num(k, 0), "end"));
      out.push('<line class="grid" x1="36" y1="' + t.f2(Y(0)) + '" x2="392" y2="' + t.f2(Y(0)) + '" stroke-dasharray="3 3"/>');
      m.a.forEach(function (y, i) { out.push(line(256, Y(y), 356, Y(m.b[i]), GAP, 1.6)); });
      [[80, 256, m.a, AIR, "1"], [160, 356, m.b, MADE, "2"]].forEach(function (g) {
        g[2].forEach(function (y) { out.push(dot(g[0], Y(y), 4, g[3]), dot(g[1], Y(y), 4, g[3])); });
        out.push(line(g[0] - 20, Y(mean(g[2])), g[0] + 20, Y(mean(g[2])), g[3], 2.6), text("num", g[0], 205, g[4]), text("num", g[1], 205, g[4]));
      });
      return out.join("");
    },
  };
})());
