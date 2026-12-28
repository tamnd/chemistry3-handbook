/* P9, chapter 8: an invented dye in light with two partners on one scale of volts, the negative values above; see figure.yaml. */
chbFigure("who-can-give-to-whom", (function () {
  var W = 480, H = 340, TOP = 44, UNIT = 66, AX = 54, INK = "#1F2328", GREY = "#6B7280", GIVE = "#B45309", TAKE = "#1D4ED8", BAD = "#B91C1C";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function py(e) { return TOP + UNIT * (e + 2); }
  function word(x, y, s, side, hex, bold) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + (bold ? ";font-weight:700" : "") + '">' + s + "</text>"; }
  function line(x0, y0, x1, y1, style) { return '<line x1="' + x0.toFixed(1) + '" y1="' + y0.toFixed(1) + '" x2="' + x1.toFixed(1) + '" y2="' + y1.toFixed(1) + '" style="' + style + '"/>'; }
  function jump(x0, y0, x1, y1, good, hex) {
    var l = Math.hypot(x1 - x0, y1 - y0), dx = (x1 - x0) / l, dy = (y1 - y0) / l, a = [x1 - 11 * dx, y1 - 11 * dy], h = good ? hex : BAD;
    return line(x0, y0, a[0], a[1], "stroke-width:" + (good ? 3 : 1.6) + (good ? "" : ";stroke-dasharray:4 5") + ";" + ink("stroke", h)) +
      '<polygon points="' + [[x1, y1], [a[0] - 5.5 * dy, a[1] + 5.5 * dx], [a[0] + 5.5 * dy, a[1] - 5.5 * dx]].map(function (p) { return p[0].toFixed(1) + "," + p[1].toFixed(1); }).join(" ") + '" style="' + ink("fill", h) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var giver = 1.1 - v.light, taker = -1.2 + v.light, out = v.q - giver, into = taker - v.d, a = out > 1e-9, b = into > 1e-9;
      return { giver: giver, taker: taker, out: Math.abs(out) < 1e-9 ? 0 : out, into: Math.abs(into) < 1e-9 ? 0 : into, say: a && b ? "both" : a ? "gives" : b ? "takes" : "neither" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', e, up = m.giver <= m.taker;
      function bar(x0, x1, y, hex) { return line(x0, y, x1, y, "stroke-width:4;" + ink("stroke", hex)); }
      out += line(AX, py(-2), AX, py(2), "stroke-width:1.2;" + ink("stroke", INK)) + word(10, 20, "V", "start");
      for (e = -2; e <= 2; e += 1) out += line(AX - 4, py(e), AX, py(e), "stroke-width:1;" + ink("stroke", INK)) + word(AX - 8, py(e) + 5, (e > 0 ? "+" : "") + t.num(e, 0), "end");
      out += word(115, 20, vi ? "ch\u1ea5t cho D" : "giver D", "middle") + word(262, 20, vi ? "ch\u1ea5t m\u00e0u" : "the dye", "middle") + word(410, 20, vi ? "ch\u1ea5t nh\u1eadn Q" : "taker Q", "middle");
      out += bar(82, 148, py(v.d), INK) + bar(212, 312, py(m.giver), GIVE) + bar(212, 312, py(m.taker), TAKE) + bar(376, 442, py(v.q), INK);
      out += word(262, py(m.giver) + (up ? -8 : 20), vi ? "cho" : "gives", "middle", GIVE, true) + word(262, py(m.taker) + (up ? 20 : -8), vi ? "nh\u1eadn" : "takes", "middle", TAKE, true);
      return out + jump(316, py(m.giver), 372, py(v.q), m.out > 0, GIVE) + jump(152, py(v.d), 208, py(m.taker), m.into > 0, TAKE);
    },
  };
})());
