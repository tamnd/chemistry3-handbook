/* A2, chapter 7: the shift of a CH3 group on the line through the four halogens, with the cloud of the proton. See figure.yaml. */
chbFigure("pull-of-the-neighbour", (function () {

  var W = 460, H = 250, L = 40, R = 430, AX = 212, BLUE = "#1D4ED8", TEAL = "#0F766E", ORANGE = "#B45309", RED = "#BE123C";
  var SLOPE = 1.5853149770547, START = -2.0071547768043;                          // the straight line through the four points
  var KNOWN = [["I", 2.66, 2.2], ["Br", 2.96, 2.7], ["Cl", 3.16, 3.0], ["F", 3.98, 4.3]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function at(shift) { return R - (R - L) * shift / 5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { shift: START + SLOPE * v.pull, say: v.pull < 2.66 ? "carbon" : Math.abs(v.pull - 3.44) < 0.051 ? "oxygen" : "line" };
    },
    draw: function (v, m, t) {
      var out = [], k, x = at(m.shift), vi = t.lang === "vi", thick = 1 - (v.pull - 2.5) / 1.9, r = 44 - 12 * (1 - thick);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 0; k < 6; k++)
        out.push('<circle fill="' + TEAL + '" fill-opacity="' + (0.03 + 0.2 * thick).toFixed(3) + '" cx="120" cy="62" r="' + (r * (1 - k / 6)).toFixed(1) + '"/>');
      out.push('<circle fill="none" stroke-width="1" stroke-dasharray="2 3" ' + ink("stroke", TEAL) + ' cx="120" cy="62" r="' + r.toFixed(1) + '"/>');
      out.push('<circle class="bg" stroke-width="3" stroke="' + BLUE + '" cx="120" cy="62" r="6"/>');
      out.push('<circle fill="' + ORANGE + '" fill-opacity="0.25" stroke-width="1.4" ' + ink("stroke", ORANGE) + ' cx="290" cy="62" r="34"/>');
      out.push(text("lab", 290, 67, vi ? "láng giềng" : "neighbour"));
      out.push(line("", 176, 62, 246, 62, ' stroke-width="' + (0.8 + 2.4 * (1 - thick)).toFixed(2) + '" ' + ink("stroke", TEAL)));
      out.push('<path d="M246 62 l-10 -5 v10 z" ' + ink("fill", TEAL) + "/>");
      out.push(line("axis", L, AX, R, AX, ' stroke-width="1"'));
      for (k = 0; k <= 5; k++) out.push(line("axis", at(k), AX, at(k), AX - 5, ' stroke-width="1"'), text("num", at(k), AX + 17, String(k)));
      out.push(text("lab", (L + R) / 2, AX + 34, vi ? "độ chuyển dịch của CH₃, ppm" : "shift of the CH₃ in ppm"));
      KNOWN.forEach(function (q) {
        out.push(line("", at(q[2]), AX, at(q[2]), AX - 34, ' stroke-width="1.2" stroke-dasharray="3 3" ' + ink("stroke", ORANGE)), text("num", at(q[2]) + 4, AX - 24, q[0], "start"));
      });
      if (m.say !== "line") {
        k = m.say === "carbon" ? ["C", 0.8] : ["O", 3.3];
        out.push(line("", at(k[1]), AX, at(k[1]), AX - 34, ' stroke-width="1.6" ' + ink("stroke", RED)), text("num", at(k[1]) + 4, AX - 24, k[0], "start"));
      }
      out.push(line("", x, AX, x, AX - 62, ' stroke-width="3.4" ' + ink("stroke", BLUE)), text("lab", x, AX - 68, t.num(m.shift, 1)));
      return out.join("");
    },
  };
})());
