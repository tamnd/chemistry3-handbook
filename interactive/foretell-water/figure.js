/* S14, chapter 10: the boiling points of H2S, H2Se and H2Te over the row of the periodic table, the line through them, and a point for
   water that the reader sets. The still picture is figs/S14/s14-10-foretell-water.py. */
chbFigure("foretell-water", (function () {
  var W = 420, H = 280, MEASURED = 100.0, FAMILY = [["H₂S", 3, -60.34], ["H₂Se", 4, -41.3], ["H₂Te", 5, -2.3]];
  var SLOPE = (FAMILY[2][2] - FAMILY[0][2]) / 2, MIDDLE = (FAMILY[0][2] + FAMILY[1][2] + FAMILY[2][2]) / 3;

  function onLine(row) { return MIDDLE + SLOPE * (row - 4); }
  function x(row) { return 62 + (row - 1.6) * 88; }
  function y(t) { return 14 + (125 - t) * 0.84; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var off = v.guess - onLine(2);
      return { above: off, gap: MEASURED - onLine(2), say: v.show ? "shown" : Math.abs(off) <= 5 ? "near" : off > 0 ? "high" : "low" };
    },
    draw: function (v, m, t) {
      function to(a, b, c, d) { return "M" + t.f2(a) + " " + t.f2(b) + "L" + t.f2(c) + " " + t.f2(d); }
      function text(a, b, s, how) { return '<text class="lab" x="' + t.f2(a) + '" y="' + t.f2(b) + '" text-anchor="' + (how || "middle") + '">' + s + "</text>"; }
      function degrees(d) { return (d < 0 ? "−" : "") + Math.abs(Math.round(d)) + " °C"; }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      for (k = -150; k <= 100; k += 50) out += '<path class="line" opacity="0.25" d="' + to(62, y(k), W - 12, y(k)) + '"/>' + text(56, y(k) + 4, degrees(k), "end");
      out += '<path class="line" d="' + to(62, 14, 62, y(-150)) + "L" + (W - 12) + " " + t.f2(y(-150)) + '"/>';
      for (k = 2; k <= 5; k++) out += text(x(k), y(-150) + 18, String(k));
      out += '<path class="path" d="' + to(x(3), y(onLine(3)), x(5.3), y(onLine(5.3))) + '"/>';
      out += '<path class="path" stroke-dasharray="6 5" d="' + to(x(3), y(onLine(3)), x(1.7), y(onLine(1.7))) + '"/>';
      FAMILY.forEach(function (f) {
        out += '<circle class="dot-a" cx="' + t.f2(x(f[1])) + '" cy="' + t.f2(y(f[2])) + '" r="5"/>' + text(x(f[1]) + 8, y(f[2]) + 20, f[0] + ", " + degrees(f[2]));
      });
      if (v.show) {
        out += '<path class="line" stroke-dasharray="2 4" d="' + to(x(2), y(onLine(2)), x(2), y(MEASURED) + 6) + '"/>';
        out += '<circle class="dot-a" cx="' + t.f2(x(2)) + '" cy="' + t.f2(y(MEASURED)) + '" r="6"/>' + text(x(2) + 12, y(MEASURED) + 4, "H₂O, " + degrees(MEASURED), "start");
      }
      out += '<circle class="atom" fill="#B45309" cx="' + t.f2(x(2)) + '" cy="' + t.f2(y(v.guess)) + '" r="7"/>';
      return out + (v.show && v.guess > 80 ? "" : text(x(2) + 14, y(v.guess) + 4, degrees(v.guess), "start"));
    },
  };
})());
