/* B1, chapter 7: a hill that the reader makes lower, and the two rate constants on a scale of powers of ten. See figure.yaml. */
chbFigure("slide-the-hill", (function () {
  var W = 420, H = 262, GREEN = "#0F6868", GREY = "#6B7280", MARK = "#B45309", RT = 0.00831446261815324 * 298.15;
  var KF = 4e-6, KR = 1e-6, TOP = RT * Math.log(1.380649e-23 * 298.15 / 6.62607015e-34 / KF), DROP = RT * Math.log(KF / KR);
  var FOOT = 214, X0 = 14, X1 = 262, PEAK = 138, BASE = 226, HIGH = 30, LOW = -7, UP = 6, LEFT = 330, RIGHT = 378;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function Y(e) { return FOOT - 1.62 * e; }
  function L(log) { return BASE - (BASE - HIGH) * (log - LOW) / (UP - LOW); }
  function raised(n) { return "10" + String(n).split("").map(function (c) { return c === "-" ? "⁻" : "⁰¹²³⁴⁵⁶⁷⁸⁹".charAt(Number(c)); }).join(""); }

  function hill(top, t) {
    var out = [], i, x, y;
    for (i = 0; i <= 100; i++) {
      x = X0 + (X1 - X0) * i / 100;
      if (x < 64) y = Y(0);
      else if (x > 212) y = Y(-DROP);
      else if (x < PEAK) y = Y(top * (1 - Math.cos(Math.PI * (x - 64) / (PEAK - 64))) / 2);
      else y = Y(-DROP + (top + DROP) * (1 + Math.cos(Math.PI * (x - PEAK) / (212 - PEAK))) / 2);
      out.push(t.f2(x) + "," + t.f2(y));
    }
    return out.join(" ");
  }
  // an arrow straight up at x, from the energy a to the energy b, with its length beside it
  function climb(x, a, b, side, t) {
    var y = Y(b);
    return '<line x1="' + x + '" y1="' + t.f2(Y(a)) + '" x2="' + x + '" y2="' + t.f2(y + 7) + '" style="stroke-width:1.6;' + ink("stroke", MARK) + '"/>' +
      '<polygon points="' + x + "," + t.f2(y) + " " + (x - 4) + "," + t.f2(y + 9) + " " + (x + 4) + "," + t.f2(y + 9) + '" style="' + ink("fill", MARK) + '"/>' +
      '<text class="lab" text-anchor="' + (side > 0 ? "start" : "end") + '" x="' + (x + 6 * side) + '" y="' + t.f2((Y(a) + y) / 2 + 4) + '">' + t.num(b - a, 0) + "</text>";
  }
  function word(x, y, text, how) { return '<text class="lab" text-anchor="' + (how || "middle") + '" x="' + x + '" y="' + t2(y) + '">' + text + "</text>"; }
  function t2(x) { return Number(x).toFixed(2); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = Math.exp(v.d / RT), half = Math.LN2 / (f * (KF + KR));
      return { log: Math.log10(f), ratio: (KF * f) / (KR * f), half: half,
        say: v.d === 0 ? "water" : half > 3600 ? "hours" : half > 60 ? "minutes" : half > 1 ? "seconds" : "blink" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", top = TOP - v.d, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, a, b;
      out.push('<polyline points="' + hill(TOP, t) + '" style="fill:none;stroke-width:1.8;' + ink("stroke", GREY) + '"/>');
      if (v.d > 0) out.push('<polyline points="' + hill(top, t) + '" style="fill:none;stroke-width:2.6;' + ink("stroke", GREEN) + '"/>');
      out.push('<line class="ref" x1="' + (X0 + 6) + '" y1="' + t.f2(Y(top)) + '" x2="' + (X1 - 6) + '" y2="' + t.f2(Y(top)) + '"/>');
      out.push(climb(X0 + 10, 0, top, 1, t), climb(X1 - 10, -DROP, top, -1, t));
      out.push(word(PEAK, Y(TOP) - 7, vi ? "trong nước" : "in water"));
      if (v.d > 0) out.push(word(PEAK, FOOT - 6, vi ? "với enzyme" : "with the enzyme"));
      out.push(word(X0 + 24, FOOT + 17, "S"), word(X1 - 24, FOOT + 17, "P"), word(X0, 14, vi ? "năng lượng, kJ/mol" : "energy, kJ/mol", "start"));
      for (n = -6; n <= 6; n += 2) {
        out.push('<line class="grid" x1="308" y1="' + t.f2(L(n)) + '" x2="' + W + '" y2="' + t.f2(L(n)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="304" y="' + t.f2(L(n) + 3.5) + '">' + raised(n) + "</text>");
      }
      a = L(Math.log10(KF) + m.log);
      b = L(Math.log10(KR) + m.log);
      [[LEFT, a], [RIGHT, b]].forEach(function (p) {
        out.push('<line x1="' + p[0] + '" y1="' + BASE + '" x2="' + p[0] + '" y2="' + t.f2(p[1]) + '" style="stroke-width:5;stroke-opacity:0.3;' + ink("stroke", GREEN) + '"/>');
        out.push('<circle cx="' + p[0] + '" cy="' + t.f2(p[1]) + '" r="5" style="' + ink("fill", GREEN) + '"/>');
      });
      out.push('<line x1="' + (LEFT + 7) + '" y1="' + t.f2(a) + '" x2="' + (RIGHT - 7) + '" y2="' + t.f2(b) + '" style="stroke-width:1;' + ink("stroke", MARK) + '"/>');
      out.push(word((LEFT + RIGHT) / 2, (a + b) / 2 - 7, "4 : 1"));
      out.push(word(LEFT, BASE + 15, "S → P"), word(RIGHT, BASE + 15, "P → S"), word(W - 4, 14, vi ? "hằng số tốc độ, 1/s" : "rate constant, 1/s", "end"));
      return out.join("");
    }
  };
})());
