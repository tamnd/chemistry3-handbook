/* P6, chapter 4: the entropy of a mole of a gas of single atoms against the temperature, S = R (ln(kT/(p L^3)) + 5/2) with
   L = h/sqrt(2 pi m k T); see figure.yaml. Grey lines: helium, argon and mercury at 1 bar. */
chbFigure("change-the-gas", (function () {
  var W = 400, H = 240, LEFT = 44, RIGHT = 340, TOP = 26, FOOT = 190, LOW = 60, HIGH = 230;
  var K = 1.380649e-23, HP = 6.62607015e-34, U = 1.66053906892e-27, R = 8.31446261815324, FACTOR = "#0F6868";
  function gas(m, T, bar) {
    var wave = HP / Math.sqrt(2 * Math.PI * m * U * K * T), q = K * T / (bar * 1e5 * wave * wave * wave);
    return { wave: 1e12 * wave, q: q, s: R * (Math.log(q) + 2.5) };
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = gas(v.mass, v.T, v.p);
      return { entropy: g.s, wave: g.wave, states: g.q / 1e6, say: v.p > 3 ? "crowded" : v.mass < 10 ? "light" : v.mass > 100 ? "heavy" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [];
      function X(T) { return LEFT + (RIGHT - LEFT) * T / 1000; }
      function Y(s) { return FOOT - (FOOT - TOP) * (s - LOW) / (HIGH - LOW); }
      function curve(mass, bar, look) {
        var d = [], T;
        for (T = 100; T <= 1000; T += 20) d.push((d.length ? "L" : "M") + t.f2(X(T)) + " " + t.f2(Y(gas(mass, T, bar).s)));
        return '<path d="' + d.join("") + '" fill="none" ' + look + "/>";
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [100, 150, 200].forEach(function (s) {
        out.push('<line class="axis" x1="' + (LEFT - 4) + '" y1="' + t.f2(Y(s)) + '" x2="' + LEFT + '" y2="' + t.f2(Y(s)) + '"/>' + text("num", LEFT - 7, Y(s) + 4, s, "end"));
      });
      [0, 200, 400, 600, 800, 1000].forEach(function (T) {
        out.push('<line class="axis" x1="' + X(T) + '" y1="' + FOOT + '" x2="' + X(T) + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(T), FOOT + 17, T));
      });
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/><line class="axis" x1="' + LEFT + '" y1="' + TOP + '" x2="' + LEFT + '" y2="' + FOOT + '"/>');
      [[4.0026, "He"], [39.95, "Ar"], [200.59, "Hg"]].forEach(function (g) {
        out.push(curve(g[0], 1, 'stroke="#6B7280" stroke-width="1" stroke-dasharray="4 3"') + text("num", RIGHT + 6, Y(gas(g[0], 1000, 1).s) + 4, g[1], "start"));
      });
      out.push(curve(v.mass, v.p, 'stroke="' + FACTOR + '" stroke-width="2.4"'));
      out.push('<circle cx="' + t.f2(X(v.T)) + '" cy="' + t.f2(Y(m.entropy)) + '" r="5" fill="' + FACTOR + '"/>');
      out.push(text("lab", 6, 14, "entropy, J/(K mol)", "start"));
      out.push(text("lab", (LEFT + RIGHT) / 2, FOOT + 38, vi ? "nhiệt độ, K" : "temperature, K"));
      return out.join("");
    }
  };
})());
