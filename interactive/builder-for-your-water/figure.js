/* E1, chapter 8: how many grams of washing soda, zeolite A or sodium citrate deal at best with all the calcium of a wash, and how much soap is
   lost when none of them is there. Each bar is the amount of calcium times a molar mass and a count. See figure.yaml. */
chbFigure("builder-for-your-water", (function () {
  var W = 400, H = 220, LEFT = 118, RIGHT = 340, FLOOR = 180;
  var WORDS = { en: ["washing soda", "zeolite A", "citrate", "soap lost"], vi: ["soda giặt", "zeolite A", "citrate", "xà phòng mất"] };
  var HEX = ["#0F6868", "#1D4ED8", "#6D28D9", "#B45309"], GRAMS = [105.99, 2191.0 / 6, 294.10, 2 * 306.46], INK = "#5A6470";

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var mol = v.hard * v.litres / 1000 / 100.09;
      return { soda: mol * GRAMS[0], zeolite: mol * GRAMS[1], citrate: mol * GRAMS[2], soap: mol * GRAMS[3], say: v.hard === 0 ? "none" : v.hard <= 100 ? "soft" : "hard" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, bars = [m.soda, m.zeolite, m.citrate, m.soap], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y;
      /* The scale has two sizes, so that the small bars of soft water are still seen; the marks below say which one is in use. */
      var most = m.soap <= 15.5 ? 16 : 50, step = most === 16 ? 4 : 10;
      function at(g) { return LEFT + (RIGHT - LEFT) * g / most; }
      for (k = 0; k <= most; k += step) {
        x = at(k);
        out.push('<line x1="' + x + '" x2="' + x + '" y1="18" y2="' + FLOOR + '" stroke-width="' + (k ? 0.6 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + x + '" y="' + (FLOOR + 18) + '" text-anchor="middle">' + k + " g</text>");
      }
      bars.forEach(function (g, i) {
        y = 26 + 39 * i;
        if (g > 0) out.push('<rect x="' + LEFT + '" y="' + y + '" width="' + (at(g) - LEFT) + '" height="26" stroke-width="1.4" style="' + ink("fill", HEX[i], 30) + ";" + ink("stroke", HEX[i]) + '"/>');
        out.push('<text class="lab" x="' + (LEFT - 8) + '" y="' + (y + 18) + '" text-anchor="end">' + words[i] + "</text>");
        out.push('<text class="lab" x="' + (at(g) + 6) + '" y="' + (y + 18) + '">' + g.toFixed(g < 10 ? 2 : 1) + " g</text>");
      });
      return decimals(out.join(""), t);
    },
  };
})());
