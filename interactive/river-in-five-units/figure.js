/* F3, chapter 2: the six main ions of the Mississippi as bars in mg/L, in mmol/L and in meq/L. */
chbFigure("river-in-five-units", (function () {
  var W = 440, H = 200, X0 = 74, FULL = 290;
  var IONS = [["Ca", "", "2+", 38, 40.078, 2], ["Mg", "", "2+", 10, 24.305, 2], ["Na", "", "+", 20, 22.990, 1], ["HCO", "3", "−", 113, 61.017, 1],
    ["SO", "4", "2−", 51, 96.06, 2], ["Cl", "", "−", 24, 35.45, 1]];

  function value(ion, u) { return u === 0 ? ion[3] : ion[3] / ion[4] * (u > 1 ? ion[5] : 1); }
  function name(ion) {
    var out = ion[0];
    if (ion[1]) { out += '<tspan dy="4" font-size="8">' + ion[1] + '</tspan><tspan dy="-8" font-size="8">' + ion[2] + "</tspan>"; }
    else { out += '<tspan dy="-4" font-size="8">' + ion[2] + "</tspan>"; }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { ca: value(IONS[0], v.u), hco: value(IONS[3], v.u), say: ["mass", "count", "charge"][v.u] };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], values = IONS.map(function (i) { return value(i, v.u); });
      var top = Math.max.apply(null, values);
      IONS.forEach(function (ion, k) {
        var y = 12 + 26 * k, w = FULL * values[k] / (v.u ? 1.8963 : 113);
        out.push('<text class="lab" x="' + (X0 - 8) + '" y="' + (y + 14) + '" text-anchor="end">' + name(ion) + "</text>",
          '<rect class="' + (values[k] === top ? "fill-a" : "fill-soft") + '" x="' + X0 + '" y="' + y + '" width="' + t.f2(w) + '" height="19"/>',
          '<text class="num" x="' + t.f2(X0 + w + 6) + '" y="' + (y + 14) + '">' + t.num(values[k], v.u ? 2 : 0) + "</text>");
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="6" x2="' + X0 + '" y2="166"/>',
        '<text class="lab" x="' + X0 + '" y="188">' + ["mg/L", "mmol/L", "meq/L"][v.u] + "</text>");
      return out.join("");
    },
  };
})());
