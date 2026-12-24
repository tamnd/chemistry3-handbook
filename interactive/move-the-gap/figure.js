/* P6, chapter 3: the sum, the energy and the heat capacity of a mole with two states against T, for a gap that you choose; see
   figure.yaml. With x = gap/(RT): q = 1 + e^-x, U = gap/(e^x + 1), C = R x^2 e^x/(e^x + 1)^2. The colours are those of figs/P6/_p6.py. */
chbFigure("move-the-gap", (function () {
  var W = 400, H = 200, TOP = 40, FOOT = 152, WIDE = 92, R = 8.314462618, HOT = 400, POINT = "#0F6868", MANY = "#B45309", ENERGY = "#BE123C";
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>";
  }
  function at(gap, T) {
    var x = gap / (R * T), a = Math.exp(-x), up = a / (1 + a);
    return { q: 1 + a, u: gap * up, c: R * x * x * up * (1 - up) };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var gap = 1000 * v.gap, m = at(gap, 298.15), lo = 1, hi = 5, i, x;
      for (i = 0; i < 60; i++) { x = (lo + hi) / 2; if (x * Math.tanh(x / 2) < 2) { lo = x; } else { hi = x; } }   // the top of the hump
      return { top: gap / (R * lo), up: (m.q - 1) / m.q, energy: m.u, say: v.gap < 1 ? "small" : v.gap < 3 ? "middle" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", gap = 1000 * v.gap, out = [];
      function n(s) { return vi ? String(s).replace(".", ",") : String(s); }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [{ key: "q", name: vi ? "tổng q" : "sum q", low: 0.9, high: 2.1, marks: [1, 1.5, 2], color: POINT },
       { key: "u", name: vi ? "năng lượng, J/mol" : "energy, J/mol", low: 0, high: 1000, marks: [0, 500, 1000], color: ENERGY },
       { key: "c", name: vi ? "nhiệt dung, J/(K mol)" : "heat cap., J/(K mol)", low: 0, high: 4.2, marks: [0, 2, 4], color: MANY }].forEach(function (g, i) {
        var left = 32 + 130 * i, path = [], T, p;
        function X(T) { return left + WIDE * T / HOT; }
        function Y(y) { return FOOT - (FOOT - TOP) * (y - g.low) / (g.high - g.low); }
        g.marks.forEach(function (y) {
          out.push('<line class="axis" x1="' + (left - 4) + '" y1="' + t.f2(Y(y)) + '" x2="' + left + '" y2="' + t.f2(Y(y)) + '"/>');
          out.push(text("num", left - 6, Y(y) + 4, n(y), "end"));
        });
        [0, 200, 400].forEach(function (T) {
          out.push('<line class="axis" x1="' + X(T) + '" y1="' + FOOT + '" x2="' + X(T) + '" y2="' + (FOOT + 4) + '"/>');
          out.push(text("num", X(T), FOOT + 16, T));
        });
        out.push('<line class="axis" x1="' + left + '" y1="' + FOOT + '" x2="' + (left + WIDE) + '" y2="' + FOOT + '"/>');
        out.push('<line class="axis" x1="' + left + '" y1="' + TOP + '" x2="' + left + '" y2="' + FOOT + '"/>');
        out.push('<line x1="' + t.f2(X(m.top)) + '" y1="' + TOP + '" x2="' + t.f2(X(m.top)) + '" y2="' + FOOT + '" stroke="#6B7280" stroke-width="1" stroke-dasharray="3 3"/>');
        for (T = 2; T <= HOT; T += 2) { p = at(gap, T)[g.key]; path.push((path.length ? "L" : "M") + X(T).toFixed(1) + " " + Y(p).toFixed(1)); }
        out.push('<path d="' + path.join("") + '" fill="none" stroke="' + g.color + '" stroke-width="2"/>');
        out.push(text("lab", left - 26, 22, g.name, "start"));
        out.push(text("lab", left + WIDE / 2, FOOT + 34, "T / K"));
      });
      return out.join("");
    }
  };
})());
