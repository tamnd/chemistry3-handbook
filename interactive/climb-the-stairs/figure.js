/* B2, chapter 5: the stairway of glycolysis for other ratios of NAD+ to NADH and of ATP to ADP; see figure.yaml. */
chbFigure("climb-the-stairs", (function () {
  var W = 460, H = 262, RT = 8.314462618 * 310.15 / 1000, GREEN = "#15803D", RED = "#BE123C", GREY = "#6B7280", CELL = 1.85 / 0.14, L = 52, B = 224;
  // standard value, quotient in mol/L without the two ratios, power of ATP : ADP, power of NAD+ : NADH, runs for one glucose
  var STEPS = [[-16.7, 0.083 / 5, -1, 0, 1], [1.67, 0.014 / 0.083, 0, 0, 1], [-14.2, 0.031 / 0.014, -1, 0, 1], [23.9, 0.14e-3 * 0.019 / 0.031, 0, 0, 1], [7.56, 0.019 / 0.14, 0, 0, 1],
    [6.30, 0.001 / 0.019 / 1e-3, 0, -1, 2], [-18.9, 0.12 / 0.001, 1, 0, 2], [4.4, 0.03 / 0.12, 0, 0, 2], [1.8, 0.023 / 0.03, 0, 0, 2], [-31.7, 0.051 / 0.023, 1, 0, 2]];
  function one(k, a, r) { var s = STEPS[k]; return s[0] + RT * (Math.log(s[1]) + s[2] * Math.log(a) + s[3] * Math.log(r)); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, o) { return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-linecap="square" stroke-opacity="' + (o || 1) + '" stroke-width="' + w + '" ' + ink("stroke", hex) + "/>"; }
  function X(u) { return L + u * 32; }
  function Y(g) { return 34 + (10 - g) * 190 / 140; }
  function stairs(a, r, w, pale) {
    var s = line(X(0), Y(0), X(1), Y(0), pale ? GREY : GREEN, w, pale ? 0.45 : 1), h = 0, k, d, hex;
    for (k = 0; k < 10; k++) {
      d = one(k, a, r); hex = pale ? GREY : d > 2.5 ? RED : GREEN;
      s += line(X(k + 1), Y(h), X(k + 1), Y(h + d * STEPS[k][4]), hex, d > 2.5 && !pale ? w + 2 : w, pale ? 0.45 : 1);
      h += d * STEPS[k][4];
      s += line(X(k + 1), Y(h), X(k + 2), Y(h), pale ? GREY : GREEN, w, pale ? 0.45 : 1);
    }
    return s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.pow(10, v.n), g = 0, k, d6 = one(5, v.a, r), d7 = one(6, v.a, r);
      for (k = 0; k < 10; k++) g += STEPS[k][4] * one(k, v.a, r);
      return { r: r, six: d6, seven: d7, g: g, say: d6 > 2.5 && d7 > 2.5 ? "both" : d6 > 2.5 ? "trays" : d7 > 2.5 ? "full" : v.a < 4 ? "hungry" : "runs" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, g;
      out += axis(L, Y(10), L, B) + axis(L, B, X(11), B);
      for (g = 0; g >= -120; g -= 20) out += axis(L - 4, Y(g), L, Y(g)) + text(L - 8, Y(g) + 4, t.num(g, 0), "end");
      for (k = 1; k < 11; k++) out += text(X(k), B + 16, k);
      out += stairs(CELL, 1000, 1.6, true) + stairs(v.a, m.r, 2.6, false);
      out += text(X(11) + 6, Y(m.g) + 4, t.num(m.g, 0), "start");
      out += text(8, 18, vi ? "năng lượng Gibbs, kJ cho một mol glucose" : "Gibbs energy, kJ for one mole of glucose", "start");
      out += line(306, 14, 326, 14, GREY, 1.6, 0.45) + text(332, 18, vi ? "lúc bắt đầu" : "at the start", "start");
      return out + text(X(5.5), H - 6, vi ? "bước" : "step");
    },
  };
})());
