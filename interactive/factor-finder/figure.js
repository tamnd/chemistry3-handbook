/* P4, chapter 7: from all meetings to the measured constant, for seven pairs of gases and a cross section to choose; see figure.yaml. All
   meetings are green, the good share is purple and the steric factor is amber, as in figs/P4/p4-07-factor-finder.py. */
chbFigure("factor-finder", (function () {

  var W = 460, H = 206, KB = 1.380649e-23, AMU = 1.6605390666e-27, T = 298.15, BASE = 160;
  // name, A in cm3/s, B in K, the two masses in g/mol: data/P4/air-factors-2004/extract/seven-pairs.csv
  var PAIRS = [["O + O₃", 8.0e-12, 2060, 15.999, 47.997],
    ["O + H₂O₂", 1.4e-12, 2000, 15.999, 34.014],
    ["HO + H₂", 7.7e-12, 2100, 17.007, 2.016],
    ["HO + NH₃", 3.5e-12, 925, 17.007, 17.031],
    ["HO + O₃", 1.70e-12, 940, 17.007, 47.997],
    ["NO + O₃", 1.4e-12, 1310, 30.006, 47.997],
    ["NO₂ + O₃", 1.4e-13, 2470, 46.005, 47.997]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function stroke(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function disc(x, y, r, hex, k, dash) {
    return '<circle r="' + r.toFixed(2) + '" cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '" fill="' + hex + '" fill-opacity="' + k + '" stroke="' + hex + '" stroke-width="1.2"' + (dash ? ' stroke-dasharray="4 3"' : "") + "/>";
  }
  function X(k) { return 30 + 40 * (Math.log(k) / Math.LN10 + 19); }
  function power(k, t) { var e = Math.floor(Math.log(k) / Math.LN10), a = k / Math.pow(10, e); if (a >= 9.95) { a = 1; e += 1; }
    return t.num(a, 1) + " × 10<tspan dy=\"-4\" font-size=\"8\">" + (e < 0 ? "−" + -e : e) + '</tspan><tspan dy="4"> </tspan>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = PAIRS[v.pick - 1], mr = p[3] * p[4] / (p[3] + p[4]) * AMU, speed = Math.sqrt(8 * KB * T / (Math.PI * mr));
      var all = v.area * 1e-14 * speed * 100, part = Math.exp(0.5 - p[2] / T), P = p[1] / (Math.sqrt(Math.E) * all), need = v.area * P;
      return { all: all * 1e10, part: 100 * part, factor: P, need: need, wide: 1000 * Math.sqrt(need / Math.PI), good: all * part, measured: p[1] * Math.exp(-p[2] / T), say: P < 0.01 ? "small" : "some" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, a = X(m.all * 1e-10), b = X(m.good), d = X(m.measured);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 24, 24, PAIRS[v.pick - 1][0], "start"), disc(300, 20, 26 * Math.sqrt(v.area / Math.PI), "#1D4ED8", 0.3), text("lab", 322, 24, "σ = " + t.num(v.area, 2) + " nm²", "start"));
      for (i = -19; i <= -9; i++) out.push(line("axis", X(Math.pow(10, i)), BASE, X(Math.pow(10, i)), BASE + 4));
      for (i = -19; i <= -9; i += 2) out.push(text("num", X(Math.pow(10, i)), BASE + 17, '10<tspan dy="-4" font-size="8">−' + -i + "</tspan>"));
      out.push(line("axis", 24, BASE, 440, BASE), text("num", 230, BASE + 36, vi ? "hằng số tốc độ cho một cặp (cm³/s)" : "rate constant for one pair (cm³/s)"));
      [[a, 62, "#0F6868", vi ? "mọi cuộc gặp" : "all meetings", m.all * 1e-10], [b, 86, "#86198F", vi ? "đủ năng lượng" : "enough energy", m.good], [d, 110, "#334155", vi ? "đo được" : "measured", 0]].forEach(function (s) {
        var left = s[4] !== 0;
        out.push(stroke(s[0], BASE, s[0], s[1] - 9, s[2], 2), text("num", s[0] + (left ? -6 : 6), s[1], s[3] + (s[4] ? " " + power(s[4], t) : ""), left ? "end" : "start"));
      });
      out.push(stroke(d, 138, b, 138, "#B45309", 1.6), stroke(d + 5, 134, d, 138, "#B45309", 1.6), stroke(d + 5, 142, d, 138, "#B45309", 1.6), text("lab", (b + d) / 2, 132, "P = " + t.num(m.factor, m.factor < 0.001 ? 5 : 4)));
      return out.join("");
    },
  };
})());
