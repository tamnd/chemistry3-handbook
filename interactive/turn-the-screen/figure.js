/* S13, chapter 2: a beam meets gold foil, and the reader turns the screen round it in the eleven stops of Geiger and Marsden, 1913.
   The bar on the right shows the count on a scale of tens. See figure.yaml. */
chbFigure("turn-the-screen", (function () {
  var W = 400, H = 230, CX = 150, CY = 178, R = 128, BEAM = "#BE123C", GOLD = "#C8961E", BACK = "#B45309", SCREEN = "#4D7C0F", INK = "#5A6470";
  var ANGLE = [15, 22.5, 30, 37.5, 45, 60, 75, 105, 120, 135, 150];
  var COUNT = [132000, 27300, 7800, 3300, 1435, 477, 211, 69.5, 51.9, 43, 33.1];
  var WORDS = { en: ["came back", "went through", "count"], vi: ["quay lại", "đi xuyên qua", "số đếm"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.round(v.stop) - 1;
      return { angle: ANGLE[k], count: Math.round(COUNT[k] + 1e-9), less: Math.round(COUNT[0] / COUNT[k]), say: k === 0 ? "first" : ANGLE[k] < 90 ? "through" : "back" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, a, x, y, back = m.angle > 90;
      var Y = function (n) { return 200 - 34 * (Math.log(n) / Math.LN10 - 1); };
      for (i = 0; i < ANGLE.length; i++) {
        a = ANGLE[i] * Math.PI / 180;
        out.push('<circle cx="' + (CX + R * Math.cos(a)).toFixed(1) + '" cy="' + (CY - R * Math.sin(a)).toFixed(1) + '" r="2.5" style="' + ink("fill", INK) + '"/>');
      }
      a = m.angle * Math.PI / 180; x = CX + R * Math.cos(a); y = CY - R * Math.sin(a);
      out.push('<rect x="6" y="' + (CY - 11) + '" width="30" height="22" style="' + ink("fill", INK, 60) + '"/>');
      out.push('<line x1="36" x2="284" y1="' + CY + '" y2="' + CY + '" stroke-width="2.4" style="' + ink("stroke", BEAM) + '"/>');
      out.push('<line x1="' + CX + '" x2="' + x.toFixed(1) + '" y1="' + CY + '" y2="' + y.toFixed(1) + '" stroke-width="1.4" stroke-dasharray="5 4" style="' + ink("stroke", back ? BACK : BEAM) + '"/>');
      out.push('<line x1="' + CX + '" x2="' + CX + '" y1="' + (CY - 24) + '" y2="' + (CY + 24) + '" stroke-width="4" style="' + ink("stroke", GOLD) + '"/>');
      out.push('<g transform="translate(' + x.toFixed(1) + " " + y.toFixed(1) + ") rotate(" + (-m.angle) + ')"><rect x="0" y="-13" width="5" height="26" style="' + ink("fill", SCREEN) + '"/><rect x="5" y="-7" width="20" height="14" style="' + ink("fill", INK, 60) + '"/></g>');
      out.push('<text class="lab" x="8" y="222" text-anchor="start">' + words[0] + '</text><text class="lab" x="284" y="222" text-anchor="end">' + words[1] + "</text>");
      for (i = 1; i <= 5; i++) out.push('<line class="grid" x1="346" x2="392" y1="' + Y(Math.pow(10, i)) + '" y2="' + Y(Math.pow(10, i)) + '"/><text class="lab" x="342" y="' + (Y(Math.pow(10, i)) + 4) + '" text-anchor="end">' + ["", "10", "100", "1000", t.lang === "vi" ? "10\u202f000" : "10,000", t.lang === "vi" ? "100\u202f000" : "100,000"][i] + "</text>");
      out.push('<rect x="354" y="' + Y(COUNT[ANGLE.indexOf(m.angle)]).toFixed(1) + '" width="30" height="' + (200 - Y(COUNT[ANGLE.indexOf(m.angle)])).toFixed(1) + '" style="' + ink("fill", back ? BACK : INK, 60) + '"/>');
      out.push('<text class="lab" x="369" y="18" text-anchor="middle">' + words[2] + "</text>");
      return out.join("");
    },
  };
})());
