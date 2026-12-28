/* T4, chapter 7: a cell with salt water, one pair of electrons after another. Each step gives one chlorine, one hydrogen and two pairs of caustic soda. */
chbFigure("count-the-pairs", (function () {
  var W = 440, H = 260, MOST = 6, GREEN = "#4D7C0F", BLUE = "#2563A8", RED = "#B4452C", GREY = "#64748B", FIRE = "#B91C1C";

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function word(x, y, text, hex, side) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="' + ink("fill", hex) + '">' + text + "</text>";
  }
  function ion(x, y, text, hex) {
    return '<circle cx="' + x + '" cy="' + y + '" r="11" style="' + ink("fill", hex, 25) + ";" + ink("stroke", hex) + ';stroke-width:1.2"/>' +
      '<text class="num" x="' + x + '" y="' + (y + 3.2) + '" text-anchor="middle" style="font-size:9px">' + text + "</text>";
  }
  function pair(x, y, r, hex) {
    return [-0.8, 0.8].map(function (s) {
      return '<circle cx="' + (x + s * r).toFixed(1) + '" cy="' + y + '" r="' + r + '" style="' + ink("fill", hex, 50) + ";" + ink("stroke", hex) + ';stroke-width:1.2"/>';
    }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return {electrons: 2 * v.steps, chlorine: v.steps, hydrogen: v.steps, soda: 2 * v.steps, say: v.steps === 0 ? "start" : v.steps < MOST ? "going" : "empty"};
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y;
      out.push('<rect x="86" y="62" width="134" height="164" style="' + ink("fill", GREEN, 12) + '"/><rect x="220" y="62" width="134" height="164" style="' + ink("fill", RED, 10) + '"/>');
      out.push('<path class="axis" fill="none" d="M86 50V226H354V50"/>');
      out.push('<path class="axis" fill="none" d="M97 40V26H343V40"/>');
      out.push('<path fill="none" d="M97 214V40M343 214V40" style="' + ink("stroke", GREY) + ';stroke-width:4"/>');
      out.push('<path fill="none" d="M220 52V226" style="' + ink("stroke", "#6D28D9") + ';stroke-width:3;stroke-dasharray:5 4"/>');
      for (k = 0; k < m.electrons; k++) {
        out.push('<circle cx="' + (220 + 17 * (k - (m.electrons - 1) / 2)) + '" cy="26" r="5" style="' + ink("fill", FIRE) + '"/>');
      }
      for (k = 0; k < MOST; k++) {
        y = 208 - 25 * k;
        if (k < MOST - v.steps) {
          out.push(ion(119, y, "Cl⁻", GREEN) + ion(143, y, "Cl⁻", GREEN) + ion(176, y, "Na⁺", BLUE) + ion(200, y, "Na⁺", BLUE));
        }
        if (k < v.steps) {
          out.push(ion(241, y, "Na⁺", BLUE) + ion(264, y, "OH⁻", RED) + ion(299, y, "Na⁺", BLUE) + ion(322, y, "OH⁻", RED));
          out.push(pair(43, y, 9, GREEN) + pair(397, y, 6, GREY));
        }
      }
      out.push(word(43, 62, vi ? "chlorine" : "chlorine", GREEN) + word(397, 62, vi ? "hydrogen" : "hydrogen", GREY));
      out.push(word(150, 246, vi ? "phía chlorine" : "side of the chlorine", GREEN) + word(290, 246, vi ? "phía xút" : "side of the soda", RED));
      out.push(word(220, 14, vi ? "electron trong dây" : "electrons in the wire", FIRE));
      return out.join("");
    },
  };
})());
