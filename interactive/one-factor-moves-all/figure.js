/* Q2, chapter 10: six computed waves of formaldehyde, one factor, six measured bands; see figure.yaml. */
chbFigure("one-factor-moves-all", (function () {
  var W = 460, H = 280, X0 = 16, X1 = 446, MID = 132, HIGH = 74, GREY = "#6B7280", LEFT = 3400, RIGHT = 900;
  var WAVES = [1197.7, 1277.7, 1561.7, 1851.6, 2917.0, 2968.2], BANDS = [1167.0, 1249.0, 1500.0, 1746.0, 2782.5, 2843.0], BEST = 0.95698541972;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function X(v) { return X0 + (X1 - X0) * (LEFT - v) / (LEFT - RIGHT); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, worst = 0;
      WAVES.forEach(function (w, i) { var d = v.factor * w - BANDS[i]; sum += d * d; worst = Math.max(worst, Math.abs(d)); });
      return { mean: Math.sqrt(sum / 6), worst: worst, say: v.factor > BEST + 0.011 ? "high" : v.factor < BEST - 0.011 ? "low" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      WAVES.forEach(function (w, i) {
        var a = X(v.factor * w), b = X(BANDS[i]);
        out += '<line x1="' + t.f2(X(w)) + '" x2="' + t.f2(X(w)) + '" y1="' + (MID - 8) + '" y2="' + (MID - HIGH) + '" style="stroke:' + ink(GREY) + ';stroke-width:1;stroke-dasharray:2 4"/>';
        out += '<line x1="' + t.f2(a) + '" x2="' + t.f2(a) + '" y1="' + MID + '" y2="' + (MID - HIGH) + '" style="stroke:' + ink(GREY) + ';stroke-width:2.4"/>';
        out += '<line x1="' + t.f2(b) + '" x2="' + t.f2(b) + '" y1="' + MID + '" y2="' + (MID + HIGH) + '" style="stroke:var(--ink, #1a1a1a);stroke-width:2.8"/>';
      });
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + MID + '" y2="' + MID + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="222" y2="222"/>';
      [3000, 2500, 2000, 1500, 1000].forEach(function (g) { out += '<line class="axis" x1="' + t.f2(X(g)) + '" x2="' + t.f2(X(g)) + '" y1="222" y2="226"/>' + text("num", X(g), 240, g); });
      out += text("lab", (X0 + X1) / 2, 264, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
      out += text("lab", X0, 24, (vi ? "tính bằng B3LYP/6-31G*, nhân với " : "computed with B3LYP/6-31G*, times ") + v.factor.toFixed(3), "start", GREY);
      return out + text("lab", X1, 24, vi ? "phía dưới: đo được" : "lower half: measured", "end");
    }
  };
})());
