/* P3, chapter 12: the reaction of CO with steam at one temperature, from the tables to the mixture; see figure.yaml. */
chbFigure("k-from-table", (function () {
  var W = 420, H = 236, R = 8.314462618 / 1000, GIBBS = "#0F6466";
  // the standard Gibbs energy of CO + H2O = CO2 + H2 in kJ/mol, from the JANAF tables (1998)
  var TS = [298.15, 400, 500, 600, 700, 800, 900, 1000, 1100, 1200, 1300, 1400, 1500];
  var GS = [
    -28.644, -24.436, -20.474, -16.689, -13.068, -9.593, -6.249, -3.021, 0.107, 3.146, 6.106, 8.998, 11.828,
  ];
  var GASES = [["CO", "#374151"], ["H₂O", "#1F6FB8"], ["CO₂", "#A8601C"], ["H₂", "#15803D"]];
  var X0 = 46, X1 = 158, U0 = 212, U1 = 324, Y0 = 200, Y1 = 26;
  function at(T) {
    for (var i = 1; i < TS.length - 1 && TS[i] < T;) i++;
    return GS[i - 1] + (GS[i] - GS[i - 1]) * (T - TS[i - 1]) / (TS[i] - TS[i - 1]);
  }
  function lg(T) { return -at(T) / (R * T) / Math.LN10; }
  function X(T, a, b) { return a + (b - a) * (T - 200) / 1300; }
  function Y(v) { return Y0 - (Y0 - Y1) * (v + 30) / 45; }
  function Z(v) { return Y0 - (Y0 - Y1) * (v + 1) / 6.3; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function seg(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function curve(fn, a, b, t) {
    var p = [], T;
    for (T = 300; T <= 1500; T += 25) p.push(t.f2(X(T, a, b)) + "," + t.f2(fn(T)));
    return p.join(" ");
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = at(v.T), k = Math.exp(-g / (R * v.T)), x = Math.sqrt(k) / (1 + Math.sqrt(k));
      return { g: g, k: k, x: x, percent: Math.round(1000 * x) / 10, say: k > 100 ? "far" : k > 1 ? "right" : "left" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], y = Y0;
      [-30, -20, -10, 0, 10].forEach(function (g) { out.push(seg(g ? "grid" : "axis", X0, Y(g), X1, Y(g)), text("num", X0 - 5, Y(g) + 4, t.num(g, 0), "end")); });
      ["0.1", "1", "10", "100", "1000", "10⁴", "10⁵"].forEach(function (s, i) { out.push(seg(i === 1 ? "axis" : "grid", U0, Z(i - 1), U1, Z(i - 1)), text("num", U0 - 5, Z(i - 1) + 4, s, "end")); });
      [[X0, X1], [U0, U1]].forEach(function (b) {
        out.push(seg("axis", b[0], Y0, b[1], Y0), seg("axis", b[0], Y0, b[0], Y1 - 4), seg("ref", X(v.T, b[0], b[1]), Y0, X(v.T, b[0], b[1]), Y1));
        [500, 1000, 1500].forEach(function (T) { out.push(text("num", X(T, b[0], b[1]), Y0 + 14, String(T))); });
        out.push(text("lab", b[1], Y0 + 28, "T, K", "end"));
      });
      out.push(text("lab", 12, 13, "ΔG°, kJ/mol", "start"), text("lab", U0 - 4, 13, "K"));
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", GIBBS) + ' points="' + curve(function (T) { return Y(at(T)); }, X0, X1, t) + '"/>');
      out.push('<polyline fill="none" stroke-width="2" ' + ink("stroke", GIBBS) + ' points="' + curve(function (T) { return Z(lg(T)); }, U0, U1, t) + '"/>');
      out.push('<circle class="dot-a" r="4" cx="' + t.f2(X(v.T, X0, X1)) + '" cy="' + t.f2(Y(m.g)) + '"/>', '<circle class="dot-a" r="4" cx="' + t.f2(X(v.T, U0, U1)) + '" cy="' + t.f2(Z(lg(v.T))) + '"/>');
      [1 - m.x, 1 - m.x, m.x, m.x].forEach(function (n, i) {
        var h = (Y0 - Y1) * n / 2;
        y -= h;
        out.push('<rect x="350" width="26" y="' + t.f2(y) + '" height="' + t.f2(h) + '" fill-opacity="0.6" ' + ink("fill", GASES[i][1]) + "/>");
        if (h > 9) out.push(text("lab", 380, y + h / 2 + 4, GASES[i][0], "start"));
      });
      out.push(text("lab", 363, Y0 + 14, vi ? "hỗn hợp" : "mixture"));
      return decimals(out.join(""), t);
    },
  };
})());
