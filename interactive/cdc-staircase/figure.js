/* T2, chapter 3: the temperature in a wall of brick with wool outside, as a row of four resistances between 20 and 0 °C. */
chbFigure("cdc-staircase", (function () {
  var W = 440, H = 224, FACE = 60, CM = 4.4, TOP = 40, DEG = 7;

  function py(temp) { return TOP + DEG * (20 - temp); }
  function clean(x, vi) { return vi ? String(x).replace(".", ",") : String(x); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var brick = v.brick / 100 / 0.7, wool = v.wool / 100 / 0.04, all = 1 / 8 + brick + wool + 1 / 25, flux = 20 / all;
      return {
        flux: flux, inner: 20 - flux / 8, between: 20 - flux * (1 / 8 + brick), outer: flux / 25,
        say: v.wool === 0 ? "bare" : wool > all / 2 ? "wool" : brick > all / 2 ? "brick" : "row",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = FACE + CM * v.brick, b = a + CM * v.wool, k, line;
      for (k = 0; k <= 20; k += 5) {
        out.push('<line class="grid" x1="12" y1="' + py(k) + '" x2="428" y2="' + py(k) + '"/>');
      }
      out.push('<rect class="fill-soft" x="' + FACE + '" y="32" width="' + t.f2(a - FACE) + '" height="156"/>');
      line = function (x) { out.push('<line class="axis" x1="' + t.f2(x) + '" y1="32" x2="' + t.f2(x) + '" y2="188"/>'); };
      line(FACE);
      line(a);
      if (v.wool > 0) { line(b); }
      for (k = 1; k < v.wool; k++) {
        out.push('<line class="grid" x1="' + t.f2(a + CM * k) + '" y1="32" x2="' + t.f2(a + CM * k) + '" y2="188"/>');
      }
      out.push('<path class="path" d="M12 ' + py(20) + "L" + (FACE - 18) + " " + py(20) + "L" + FACE + " " + t.f2(py(m.inner)) + "L" + t.f2(a) + " " + t.f2(py(m.between))
        + "L" + t.f2(b) + " " + t.f2(py(m.outer)) + "L" + t.f2(b + 18) + " " + py(0) + "L428 " + py(0) + '"/>');
      out.push('<circle class="dot" r="4" cx="' + FACE + '" cy="' + t.f2(py(m.inner)) + '"/>');
      out.push('<circle class="dot" r="4" cx="' + t.f2(a) + '" cy="' + t.f2(py(m.between)) + '"/>');
      out.push('<circle class="dot" r="4" cx="' + t.f2(b) + '" cy="' + t.f2(py(m.outer)) + '"/>');
      out.push('<text class="lab" x="12" y="30" text-anchor="start">20 °C</text>');
      out.push('<text class="lab" x="428" y="200" text-anchor="end">0 °C</text>');
      out.push('<text class="lab" x="220" y="20" text-anchor="middle">' + clean(m.flux.toPrecision(2), vi) + " W/m²</text>");
      out.push('<text class="lab" x="' + t.f2((FACE + a) / 2) + '" y="203" text-anchor="middle">' + (vi ? "gạch" : "brick") + "</text>");
      if (v.wool > 0) {
        out.push('<text class="lab" x="' + t.f2((a + b) / 2) + '" y="218" text-anchor="middle">' + (vi ? "bông cách nhiệt" : "wool") + "</text>");
      }
      return out.join("");
    },
  };
})());
