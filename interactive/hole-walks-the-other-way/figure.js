/* M2, chapter 8: eight seats, seven electrons and one empty seat that walks to the right. See figure.yaml. */
chbFigure("hole-walks-the-other-way", (function () {

  var W = 460, H = 180, BLUE = "#1D4ED8", RED = "#BE123C", ATOM = "#4B5563", X = 55, STEP = 50, Y = 84;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function arrow(x1, x2, y, hex) {
    var d = x2 > x1 ? -1 : 1;
    return '<path fill="none" stroke-width="2" ' + ink("stroke", hex) + ' d="M' + x1 + " " + y + "H" + x2 + "M" + (x2 + 7 * d) + " " + (y - 5) + "L" + x2 + " " + y + "L" + (x2 + 7 * d) + " " + (y + 5) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { electrons: v.s, hole: v.s, say: v.s < 0.5 ? "begin" : v.s > 6.5 ? "end" : "middle" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", s, free = Math.round(v.s), at = X + STEP * free, who;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (s = 0; s < 8; s++) {
        out.push('<line x1="' + (X + STEP * s - 18) + '" x2="' + (X + STEP * s + 18) + '" y1="' + (Y + 20) + '" y2="' + (Y + 20) + '" stroke-width="2.4" ' + ink("stroke", ATOM) + "/>");
        if (s === free) {
          out.push('<circle cx="' + at + '" cy="' + Y + '" r="13" fill="none" stroke-width="2.2" stroke-dasharray="4 3" ' + ink("stroke", RED) + "/>");
        } else {
          who = s < free ? s + 1 : s;
          out.push('<circle cx="' + (X + STEP * s) + '" cy="' + Y + '" r="13" fill="' + BLUE + '" fill-opacity="' + (s < free ? 0.85 : 0.35) + '"/>');
          out.push(text("lab", X + STEP * s, Y + 5, String(who)));
        }
      }
      if (free > 0) out.push(arrow(at - 6, at - STEP + 6, Y - 26, BLUE), arrow(X, at, Y + 40, RED));
      out.push(text("lab", W / 2, 24, vi ? "electron bước sang trái" : "the electrons step to the left"), text("lab", W / 2, H - 22, vi ? "ghế trống đi sang phải" : "the empty seat goes to the right"));
      return out.join("");
    },
  };
})());
