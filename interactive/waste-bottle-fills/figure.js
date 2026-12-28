/* F2, chapter 13: a class rinses with acetone each day, and a waste bottle fills. The reader chooses the class, the rinse and the bottle;
   steps go up to the line at four fifths, and the bottle beside them shows the last day that fits. See figure.yaml. */
chbFigure("waste-bottle-fills", (function () {
  var W = 400, H = 250, HOT = "#B5441A", WATER = "#3B78A8", INK = "#5A6470";
  var WORDS = { en: ["L in the bottle", "days"], vi: ["L trong chai", "ngày"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  /* A round step for the axis of the days: 1, 2, 5, 10, 20 ... with at most eight marks. */
  function step(top) { var s = 1, k = 0; while (top / s > 8) { s *= [2, 2.5, 2][k % 3]; k += 1; } return s; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var day = v.students * v.each / 1000, line = 0.8 * v.bottle, days = Math.floor(line / day + 1e-9);
      return { day: day, line: line, days: days, say: days === 0 ? "none" : days < 5 ? "week" : days < 15 ? "fair" : "long" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, x0 = 34, x1 = 268, y0 = 214, y1 = 34, top = Math.max(10, m.days + 2), i, s;
      var X = function (d) { return (x0 + (x1 - x0) * d / top).toFixed(1); }, Y = function (l) { return (y0 - (y0 - y1) * l / 5).toFixed(1); };
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], path = "M" + X(0) + " " + Y(0), fill = m.days * m.day;
      for (i = 1; i <= 5; i++) {
        out.push('<line class="grid" x1="' + x0 + '" x2="' + x1 + '" y1="' + Y(i) + '" y2="' + Y(i) + '"/>');
        out.push('<text class="lab" x="' + (x0 - 6) + '" y="' + (+Y(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      s = step(top);
      for (i = 0; i <= top; i += s) out.push('<text class="lab" x="' + X(i) + '" y="' + (y0 + 16) + '" text-anchor="middle">' + i + "</text>");
      out.push('<text class="lab" x="' + (x0 - 6) + '" y="18" text-anchor="start">' + words[0] + "</text>");
      out.push('<text class="lab" x="' + ((x0 + x1) / 2) + '" y="' + (y0 + 32) + '" text-anchor="middle">' + words[1] + "</text>");
      out.push('<line x1="' + x0 + '" x2="386" y1="' + Y(m.line) + '" y2="' + Y(m.line) + '" stroke-width="1.4" stroke-dasharray="5 4" style="' + ink("stroke", WATER) + '"/>');
      for (i = 1; i <= m.days; i++) path += "V" + Y(i * m.day) + "H" + X(i);
      out.push('<path d="' + path + '" fill="none" stroke-width="2" style="' + ink("stroke", HOT) + '"/>');
      out.push('<polyline class="axis" fill="none" points="' + x0 + "," + y1 + " " + x0 + "," + y0 + " " + x1 + "," + y0 + '"/>');
      out.push('<rect x="300" y="' + Y(fill) + '" width="72" height="' + (y0 - Y(fill)).toFixed(1) + '" style="' + ink("fill", HOT, 40) + '"/>');
      out.push('<rect x="300" y="' + Y(v.bottle) + '" width="72" height="' + (y0 - Y(v.bottle)).toFixed(1) + '" fill="none" stroke-width="1.6" style="' + ink("stroke", INK) + '"/>');
      out.push('<rect x="322" y="' + (+Y(v.bottle) - 12).toFixed(1) + '" width="28" height="12" style="' + ink("fill", INK) + '"/>');
      out.push('<text class="lab" x="336" y="' + (y0 + 16) + '" text-anchor="middle">' + v.bottle + " L</text>");
      return decimals(out.join(""), t);
    },
  };
})());
