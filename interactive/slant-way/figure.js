/* P9, chapter 12: the way of sunlight through a flat layer of ozone, and what is left of three colours; see figure.yaml. DEPTH is sigma N of 305, 315 and
   330 nm for the Sun straight above. Still picture: figs/P9/p9-12-pictures.py (slant). */
chbFigure("slant-way", (function () {
  var W = 420, H = 250, PX = 34, PY = 214, LOW = 200, HIGH = 176, OZONE = "#6D28D9", SUN = "#B45309", NM = [305, 315, 330], INKS = ["#A6215F", "#C0266F", "#C15066"];
  var DEPTH = [1.814, 0.4679, 0.05763];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = 1 / Math.cos(v.angle * Math.PI / 180);
      return { way: f, a: 100 * Math.exp(-DEPTH[0] * f), b: 100 * Math.exp(-DEPTH[1] * f), c: 100 * Math.exp(-DEPTH[2] * f), say: v.angle <= 30 ? "above" : v.angle <= 60 ? "middle" : "low" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], a = v.angle * Math.PI / 180, ux = Math.sin(a), uy = -Math.cos(a), r = Math.min(270, 180 / Math.cos(a)), k, x, h;
      function at(y) { return PX + (PY - y) * Math.tan(a); }
      out.push('<rect fill-opacity="0.18" ' + ink("fill", OZONE) + ' x="8" y="' + HIGH + '" width="322" height="' + (LOW - HIGH) + '"/>', '<rect fill-opacity="0.5" ' + ink("fill", "#8A6A3B") + ' x="8" y="' + PY + '" width="322" height="8"/>');
      out.push('<line stroke-width="2" ' + ink("stroke", SUN) + ' x1="' + (PX + (r - 14) * ux).toFixed(1) + '" y1="' + (PY + (r - 14) * uy).toFixed(1) + '" x2="' + (PX + 7 * ux).toFixed(1) + '" y2="' + (PY + 7 * uy).toFixed(1) + '"/>');
      out.push('<path ' + ink("fill", SUN) + ' d="M' + PX + " " + PY + "L" + (PX + 9 * ux - 4 * uy).toFixed(1) + " " + (PY + 9 * uy + 4 * ux).toFixed(1) + "L" + (PX + 9 * ux + 4 * uy).toFixed(1) + " " + (PY + 9 * uy - 4 * ux).toFixed(1) + 'Z"/>');
      out.push('<line stroke-width="6" ' + ink("stroke", OZONE) + ' x1="' + at(LOW).toFixed(1) + '" y1="' + LOW + '" x2="' + at(HIGH).toFixed(1) + '" y2="' + HIGH + '"/>');
      out.push('<circle r="10" fill-opacity="0.45" stroke-width="1.5" ' + ink("fill", SUN) + ' cx="' + (PX + r * ux).toFixed(1) + '" cy="' + (PY + r * uy).toFixed(1) + '"/>');
      out.push(text("lab", 12, 240, vi ? "mặt đất" : "ground", "start"), text("lab", 250, 240, vi ? "ozone: màu tím" : "ozone: violet"));
      out.push('<line class="axis" x1="338" x2="414" y1="' + PY + '" y2="' + PY + '"/>', text("lab", 376, 16, vi ? "còn lại, %" : "left, %"));
      [m.a, m.b, m.c].forEach(function (s, i) {
        x = 340 + 25 * i;
        h = 1.55 * s;
        out.push('<rect fill="none" stroke-opacity="0.35" ' + ink("stroke", INKS[i]) + ' x="' + x + '" y="59" width="21" height="155"/><rect fill-opacity="0.7" ' + ink("fill", INKS[i]) + ' x="' + x + '" y="' + (PY - h).toFixed(1) + '" width="21" height="' + h.toFixed(1) + '"/>');
        out.push(text("num", x + 10.5, 230, String(NM[i])), text("num", x + 10.5, 52, t.num(s, 0)));
      });
      out.push(text("num", 376, 245, "nm"));
      return out.join("");
    },
  };
})());
