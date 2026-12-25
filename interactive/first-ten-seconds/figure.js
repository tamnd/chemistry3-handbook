/* B2, chapter 3: phosphocreatine and ATP in an invented muscle, with the three rules of the text; see figure.yaml. */
chbFigure("first-ten-seconds", (function () {
  var W = 460, H = 270, STORE = "#B45309", COIN = "#86198F", X0 = 46, X1 = 440, Y0 = 220, Y1 = 34;
  var CR = 42, EVEN = 166, ATP = 8.2, PCR = 0.85 * CR, ADP = ATP * (CR - PCR) / PCR / EVEN;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, hex) {
    return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function X(s) { return X0 + s / 10 * (X1 - X0); }
  function Y(c) { return Y0 - c / 40 * (Y0 - Y1); }
  // Creatine kinase at rest: ATP (creatine) = 166 (phosphocreatine) (ADP). All phosphate groups above ADP are ATP and phosphocreatine.
  function state(used) {
    var all = ATP + ADP, sum = Math.max(0, ATP + PCR - used), lo = Math.max(0, sum - CR), hi = Math.min(all, sum), m, i;
    for (i = 0; i < 80; i++) {
      m = (lo + hi) / 2;
      if (m * (CR - sum + m) > EVEN * (sum - m) * (all - m)) hi = m; else lo = m;
    }
    return { atp: lo, adp: all - lo, pcr: sum - lo };
  }
  function curve(use, key, hex) {
    var pts = [], i;
    for (i = 0; i <= 200; i++) pts.push(X(i / 20).toFixed(1) + "," + Y(state(use * i / 20)[key]).toFixed(1));
    return '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2.4" ' + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v.use * v.time);
      return { pcr: s.pcr, atp: s.atp, adp: s.adp, say: s.atp > 0.95 * ATP ? "pays" : s.atp > 0.05 * ATP ? "falls" : "gone" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = 0; k <= 10; k += 2) out += axis(X(k), Y0, X(k), Y0 + 4) + text(X(k), Y0 + 18, k);
      for (k = 0; k <= 40; k += 10) out += axis(X0 - 4, Y(k), X0, Y(k)) + text(X0 - 8, Y(k) + 4, k, "end");
      out += axis(X0, Y0, X1, Y0) + axis(X0, Y0, X0, Y1);
      out += text(8, 18, "mmol/L", "start") + text((X0 + X1) / 2, Y0 + 40, vi ? "thời gian làm việc nặng, s" : "time in hard work, s");
      out += '<line x1="' + X(0) + '" y1="' + Y(ATP).toFixed(1) + '" x2="' + X(ATP / v.use).toFixed(1) + '" y2="' + Y(0) + '" stroke-width="1.5" stroke-dasharray="5 4" ' + ink("stroke", COIN) + "/>";
      out += curve(v.use, "pcr", STORE) + curve(v.use, "atp", COIN);
      out += '<line x1="' + X(v.time).toFixed(1) + '" y1="' + Y0 + '" x2="' + X(v.time).toFixed(1) + '" y2="' + Y1 + '" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>";
      [["pcr", STORE], ["atp", COIN]].forEach(function (p) { out += '<circle cx="' + X(v.time).toFixed(1) + '" cy="' + Y(m[p[0]]).toFixed(1) + '" r="4.5" ' + ink("fill", p[1]) + "/>"; });
      out += text(X1, 18, "phosphocreatine", "end", STORE) + text(X1 - 118, 18, "ATP", "end", COIN);
      return out + text(X1 - 160, 18, vi ? "nét đứt: ATP không có kho" : "dashed: ATP without the store", "end", COIN);
    },
  };
})());
