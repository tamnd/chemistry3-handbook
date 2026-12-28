/* P9, chapter 7: two arrows and the factor of their directions; see figure.yaml. */
chbFigure("arrows-and-directions", (function () {
  var W = 460, H = 210, GX = 120, TX = 340, MID = 92, LONG = 62, GIVER = "#1D4ED8", TAKER = "#A16207";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function arrow(x, angle, color, t) {
    var a = angle * Math.PI / 180, c = Math.cos(a), s = -Math.sin(a), px = x + LONG * c, py = MID + LONG * s, bx = x + (LONG - 16) * c, by = MID + (LONG - 16) * s;
    return '<line x1="' + t.f2(x - LONG * c) + '" y1="' + t.f2(MID - LONG * s) + '" x2="' + t.f2(bx) + '" y2="' + t.f2(by) + '" style="stroke:' + ink(color) + ';stroke-width:5"/><polygon points="' + t.f2(px) + "," + t.f2(py) + " " + t.f2(bx - 8 * s) + "," + t.f2(by + 8 * c) + " " +
      t.f2(bx + 8 * s) + "," + t.f2(by - 8 * c) + '" style="fill:' + ink(color) + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = v.g * Math.PI / 180, b = v.t * Math.PI / 180, q = Math.sin(a) * Math.sin(b) - 2 * Math.cos(a) * Math.cos(b), k = q * q;
      return { k: k, r0: 5.85 * Math.pow(1.5 * k, 1 / 6), say: k < 0.01 ? "none" : k < 2 / 3 ? "less" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<line x1="30" x2="430" y1="' + MID + '" y2="' + MID + '" style="stroke:' + ink("#6B7280") + ';stroke-width:1.2;stroke-dasharray:5 4"/>' + arrow(GX, v.g, GIVER, t) + arrow(TX, v.t, TAKER, t);
      out += text("lab", GX, 182, (vi ? "chất cho, " : "giver, ") + v.g + "°", "middle", GIVER) + text("lab", TX, 182, (vi ? "chất nhận, " : "taker, ") + v.t + "°", "middle", TAKER);
      return out + text("lab", (GX + TX) / 2, 26, "κ² = " + t.num(m.k, 2), "middle");
    }
  };
})());
