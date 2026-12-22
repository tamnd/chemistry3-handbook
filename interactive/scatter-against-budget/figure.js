/* F3, chapter 5: ten fillings of a jug against one budget. The ten numbers of Z are fixed, so that only the two sliders
   move the picture. A filling scatters by 0.91 percent in the budget, and the mean of ten is uncertain by 1.66 percent.
   The still picture is figs/F3/f3-05-scatter-against-budget.py. */
chbFigure("scatter-against-budget", (function () {
  var W = 400, H = 232, READ = "#4C7391", MEAN = "#B3471B", SPREAD = "#5B3E8C", LATER = "#8A5A00", ONE = 0.91, TEN = 1.66;
  var Z = [-0.56, 0.83, -0.26, 1.56, 1.54, 0.11, -0.43, 0.6, -1.53, -0.76], MID = 200, UNIT = 15.5, Y0 = 194;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function at(x) { return (MID + UNIT * x).toFixed(1); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = Z.map(function (z) { return v.scatter * z + v.push; });
      var off = x.reduce(function (a, b) { return a + b; }, 0) / 10;
      var s = Math.sqrt(x.reduce(function (a, b) { return a + (b - off) * (b - off); }, 0) / 9), far = Math.abs(off) > 2 * TEN, say = "fits";
      if (s > 1.5 * ONE) say = far ? "both" : "wide";
      else if (far) say = "far";
      else if (s < 0.5 * ONE) say = "narrow";
      return { s: s, gap: off, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      for (k = -12; k <= 12; k += 4) {
        out.push('<line class="tick" x1="' + at(k) + '" y1="' + Y0 + '" x2="' + at(k) + '" y2="' + (Y0 + 4) + '"/>');
        out.push('<text class="num" x="' + at(k) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + (k < 0 ? "−" : "") + t.num(Math.abs(k), 0) + "</text>");
      }
      out.push('<line class="axis" x1="' + at(-12.6) + '" y1="' + Y0 + '" x2="' + at(12.6) + '" y2="' + Y0 + '"/>');
      out.push('<text class="lab" x="' + MID + '" y="' + (Y0 + 33) + '" text-anchor="middle">' + (vi ? "phần trăm, so với giá trị đã biết" : "percent from the known value") + "</text>");
      out.push('<line x1="' + MID + '" y1="8" x2="' + MID + '" y2="' + Y0 + '" stroke-width="1.6" stroke-dasharray="5 4" style="' + ink("stroke", LATER) + '"/>');
      Z.forEach(function (z, i) {
        out.push('<circle cx="' + at(v.scatter * z + v.push) + '" cy="' + (16 + 13 * i) + '" r="4" style="' + ink("fill", READ) + '"/>');
      });
      [[ONE, 158, MEAN], [TEN, 176, SPREAD]].forEach(function (b) {
        var st = '" stroke-width="2.2" style="' + ink("stroke", b[2]) + '"/>';
        out.push('<line x1="' + at(m.gap - b[0]) + '" y1="' + b[1] + '" x2="' + at(m.gap + b[0]) + '" y2="' + b[1] + st);
        [-1, 1].forEach(function (g) { out.push('<line x1="' + at(m.gap + g * b[0]) + '" y1="' + (b[1] - 5) + '" x2="' + at(m.gap + g * b[0]) + '" y2="' + (b[1] + 5) + st); });
      });
      return out.join("");
    },
  };
})());
