/* B2, chapter 3: what ATP can pay, from three concentrations; see figure.yaml. */
chbFigure("slide-three-numbers", (function () {
  var W = 460, H = 270, GIBBS = "#15803D", CELL = "#0F6868", RT = 8.314462618e-3 * 310.15, ST = -30.5, TOP = 34, FOOT = 244, X0 = 186, X1 = 440, YQ = 196;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function Y(g) { return TOP - g / 75 * (FOOT - TOP); }
  function X(p) { return X0 + (p + 7) / 13 * (X1 - X0); }                       // p is a power of ten, from −7 to 6
  function bar(a, b, share) {
    return '<rect x="66" y="' + Y(a).toFixed(1) + '" width="54" height="' + (Y(b) - Y(a)).toFixed(1) + '" fill="' + GIBBS + '" fill-opacity="' + share + '" stroke-width="1.2" ' + ink("stroke", GIBBS) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.d * v.p / v.t / 1000, rest = -ST / RT / Math.LN10, power = Math.log10(q), g = ST + RT * Math.log(q);
      return { power: power, away: rest - power, g: g, say: g < -50 ? "deep" : g < -46 ? "good" : "tired" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, rest = m.power + m.away;
      out += text(8, 18, vi ? "ΔG của ATP, kJ/mol" : "ΔG of ATP, kJ/mol", "start");
      out += bar(0, Math.max(ST, m.g), 0.2) + (m.g < ST ? bar(ST, m.g, 0.6) : "");
      for (k = 0; k <= 75; k += 15) out += axis(50, Y(-k), 54, Y(-k)) + text(46, Y(-k) + 4, (k ? "−" : "") + k, "end");
      out += axis(54, TOP, 54, FOOT) + axis(54, TOP, 128, TOP);
      out += '<line x1="54" y1="' + Y(ST).toFixed(1) + '" x2="134" y2="' + Y(ST).toFixed(1) + '" stroke-width="1.4" stroke-dasharray="5 3" ' + ink("stroke", "#1F2937") + "/>";
      out += text(93, Y(m.g) + 15, t.num(m.g, 1).replace("-", "−"), "middle", GIBBS);
      out += axis(X0, YQ, X1, YQ);
      for (k = -6; k <= 6; k += 3) out += axis(X(k), YQ, X(k), YQ + 5) + text(X(k), YQ + 20, k ? (k === 3 ? "1000" : "10" + (k < 0 ? "⁻" : "") + (Math.abs(k) === 6 ? "⁶" : "³")) : "1");
      out += text((X0 + X1) / 2, YQ + 42, vi ? "thương số [ADP][Pᵢ]/[ATP], mol/L" : "quotient [ADP][Pᵢ]/[ATP], mol/L");
      out += '<line x1="' + X(m.power).toFixed(1) + '" y1="96" x2="' + X(m.power).toFixed(1) + '" y2="' + YQ + '" stroke-width="3" ' + ink("stroke", CELL) + "/>";
      out += '<line x1="' + X(rest).toFixed(1) + '" y1="96" x2="' + X(rest).toFixed(1) + '" y2="' + YQ + '" stroke-width="3" ' + ink("stroke", GIBBS) + "/>";
      out += text(X(m.power), 88, vi ? "tế bào" : "cell", "middle", CELL) + text(X(rest), 88, vi ? "cân bằng" : "rest", "middle", GIBBS);
      out += '<line x1="' + (X(m.power) + 3).toFixed(1) + '" y1="150" x2="' + (X(rest) - 3).toFixed(1) + '" y2="150" stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", "#6B7280") + "/>";
      return out + text((X(m.power) + X(rest)) / 2, 142, vi ? "khoảng cách" : "distance");
    },
  };
})());
