/* S15, chapter 3: one mass, three substances, and their moles as bars.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-03-pick-a-gram.py. */
chbFigure("pick-a-gram", (function () {
  var W = 400, H = 210, MARK = "#0F6868", MASS = [18.0, 58.4, 342], X = [75, 200, 325], BASE = 145, HIGH = 105, FULL = 3;   // a bar of the full height is 3 mol

  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle">' + s + "</text>"; }
  function two(x) { return x >= 1 ? 1 : x >= 0.1 ? 2 : x >= 0.01 ? 3 : 4; }     // two digits

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { water: v.m / MASS[0], salt: v.m / MASS[1], sugar: v.m / MASS[2], say: v.m < 18 ? "few" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = [m.water, m.salt, m.sugar], names = vi ? ["nước", "muối ăn", "đường"] : ["water", "salt", "sugar"], i, h;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 3; i++) {
        h = HIGH * n[i] / FULL;
        out.push('<rect x="' + (X[i] - 20) + '" y="' + (BASE - h).toFixed(2) + '" width="40" height="' + h.toFixed(2) + '" fill="' + MARK + '" style="fill:color-mix(in srgb, ' + MARK
          + ' 78%, var(--ink, #1a1a1a))" fill-opacity="0.6"/>');
        out.push(text("lab", X[i], BASE - h - 6, t.num(n[i], two(n[i])) + " mol"));
        out.push('<rect class="axis" fill="none" x="' + (X[i] - 36) + '" y="152" width="72" height="24" rx="4"/>' + text("lab", X[i], 169, t.num(v.m, 0) + " g"));
        out.push(text("lab", X[i], 195, names[i]));
      }
      out.push('<line class="axis" x1="20" y1="' + BASE + '" x2="380" y2="' + BASE + '"/>');
      return out.join("");
    },
  };
})());
