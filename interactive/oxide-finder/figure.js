/* I1, chapter 5: the heat that drives the oxygen out of a solid, against what the entropy pays. See figure.yaml. */
chbFigure("oxide-finder", (function () {
  var W = 440, H = 290, ZERO = 236, K = 1.45, PULL = "#B45309", KEEP = "#0F6868", LOSE = "#0284C7";
  var NEED = [36.4, 96.7, 132.6, 133.1, 9.6, 75.7, 85.4], GAIN = [0.0826, 0.0682], METAL = ["Li", "Na", "K", "Rb", "Na", "K", "Rb"];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, style) { return '<text class="lab" text-anchor="' + (at || "middle") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" style="' + (style || "") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pays = GAIN[v.solid < 4 ? 0 : 1] * (v.warm + 273.15);
      return { need: NEED[v.solid], pays: pays, say: pays < NEED[v.solid] ? "keeps" : "loses" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], first = v.solid < 4, line;
      [0, 50, 100].forEach(function (e) { out.push('<line class="grid" x1="34" x2="432" y1="' + (ZERO - K * e) + '" y2="' + (ZERO - K * e) + '"/>', word(28, ZERO - K * e + 4, e, "end")); });
      out.push(word(28, 14, "kJ", "end"));
      NEED.forEach(function (q, i) {
        var x = 44 + 54 * i + (i > 3 ? 16 : 0), on = i === v.solid, pays = GAIN[i < 4 ? 0 : 1] * (v.warm + 273.15), hex = pays < q ? KEEP : LOSE;
        out.push('<rect x="' + x + '" y="' + (ZERO - K * q).toFixed(1) + '" width="40" height="' + (K * q).toFixed(1) + '" style="' + ink("fill", hex) + ";fill-opacity:" + (on ? 1 : 0.28) + '"/>');
        out.push(word(x + 20, ZERO + 17, METAL[i] + (i < 4 ? "₂O₂" : "O₂"), "middle", on ? "font-weight:700" : ""));
        if (on) out.push(word(x + 20, Math.min(ZERO - K * q, ZERO - K * pays) - 7, t.num(q, 1)));
      });
      line = ZERO - K * m.pays;
      out.push('<line x1="' + (first ? 38 : 270) + '" x2="' + (first ? 252 : 430) + '" y1="' + line.toFixed(1) + '" y2="' + line.toFixed(1) + '" style="stroke-width:3;stroke-dasharray:7 4;' + ink("stroke", PULL) + '"/>');
      out.push(word(first ? 145 : 350, ZERO + 42, first ? "M₂O₂ → M₂O + ½ O₂" : "2 MO₂ → M₂O₂ + O₂"));
      return out.join("");
    }
  };
})());
