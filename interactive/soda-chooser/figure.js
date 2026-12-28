/* F4, chapter 1: a mass of one of three sodas, with the sodium inside and the gas that it gives. The dashed marks are those
   of 5.0 g of baking soda. The numbers are in figure.yaml. The still twin is figs/F4/f4-01-soda-bars.py. */
chbFigure("soda-chooser", (function () {
  var W = 400, H = 196, X0 = 24, K = 66, TH = 34;
  var NA = 22.990, WATER = 2 * 1.008 + 15.999, GAS = 12.011 + 2 * 15.999;
  var BAKING = NA + 1.008 + 12.011 + 3 * 15.999, WASHING = 2 * NA + 12.011 + 3 * 15.999;
  var MOLAR = [BAKING, WASHING, WASHING + 10 * WATER], COUNT = [1, 2, 2], SAY = ["baking", "washing", "crystals"];
  var MARK = "#0F6868", BAND = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function row(y, value, first, words, hex, t) {
    var mark = X0 + K * first;
    return text("lab", X0, y - 8, words, "start") +
      '<rect fill="' + hex + '" fill-opacity="0.22" stroke-width="1.4" ' + ink("stroke", hex) + ' x="' + X0 + '" y="' + y + '" width="' + (K * value).toFixed(1) + '" height="' + TH + '"/>' +
      '<line stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", hex) + ' x1="' + mark.toFixed(1) + '" y1="' + (y - 4) + '" x2="' + mark.toFixed(1) + '" y2="' + (y + TH + 4) + '"/>' +
      text("lab", X0 + 6, y + 22, t.f2(value) + " g", "start");
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.mass / MOLAR[v.kind - 1];
      return { sodium: n * COUNT[v.kind - 1] * NA, gas: n * GAS, say: SAY[v.kind - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        row(34, m.sodium, 5 / BAKING * NA, vi ? "natri bên trong" : "sodium inside", MARK, t) +
        row(110, m.gas, 5 / BAKING * GAS, vi ? "khí khi đủ acid" : "gas with enough acid", BAND, t) +
        text("lab", X0, 182, vi ? "nét đứt: 5,0 g baking soda" : "dashed: 5.0 g of baking soda", "start"), t);
    },
  };
})());
