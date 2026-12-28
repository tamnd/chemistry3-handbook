/* E4, chapter 12: a chimney grows from outside to inside; see figure.yaml. */
chbFigure("a-chimney-grows", (function () {
  var W = 460, H = 270, X = 138, Y = 135, S = 84, AN = "#8B93A1", ZN = "#5B4636", CU = "#B98A00", HOT = "#C2570C", SEA = "#2F6FB3";
  var STATES = [[1, []], [1, [[1.22, AN]]], [0.8, [[1.26, AN], [1.05, ZN], [0.92, CU]]], [0.55, [[1.3, AN], [1.08, ZN], [0.82, CU]]]];
  var SAY = ["jet", "pipe", "inside", "thick"], SHARE = {};
  SHARE[AN] = 0.16; SHARE[ZN] = 0.6; SHARE[CU] = 0.7;
  function text(c, x, y, s, anchor, hex) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? ' style="fill:' + hex + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, c, d, hex, wide, dash) {
    return '<path d="M' + a.toFixed(1) + " " + b.toFixed(1) + "L" + c.toFixed(1) + " " + d.toFixed(1) + '" style="fill:none;stroke:' + hex + ";stroke-width:" + (wide || 1) + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function curve(points, hex, wide, dash) {
    return '<path d="M' + points.map(function (p) { return p[0].toFixed(1) + " " + p[1].toFixed(1); }).join("L") + '" style="fill:none;stroke:' + hex + ";stroke-width:" + wide + (dash ? ";stroke-dasharray:5 4" : "") + '"/>';
  }
  function disc(r, hex, share) { // on paper first, so that the ring below does not shine through
    var at = '<circle cx="' + X + '" cy="' + Y + '" r="' + (S * r).toFixed(1) + '" style="';
    return at + 'fill:var(--paper, #fff)"/>' + at + "fill:" + hex + ";fill-opacity:" + share + ";stroke:" + ink(hex) + ';stroke-width:1.4"/>';
  }
  function lead(r, up, y, words, more) { // from the ring at radius r and angle up to a label on the right
    var x = X + S * r * Math.cos(up), z = Y - S * r * Math.sin(up);
    return '<circle cx="' + x.toFixed(1) + '" cy="' + z.toFixed(1) + '" r="2.5" style="fill:var(--ink, #1a1a1a)"/>' + line(x, z, 268, y, "var(--ink, #1a1a1a)", 0.8) + text("lab", 273, y + 4, words, "start") + (more ? text("lab", 273, y + 19, more, "start") : "");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STATES[v.step - 1];
      return { rings: s[1].length, channel: 100 * s[0], say: SAY[v.step - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s = STATES[v.step - 1], i, rings = s[1];
      out += '<rect x="16" y="13" width="244" height="244" style="fill:' + SEA + ';fill-opacity:.2"/>';
      for (i = 0; i < rings.length; i++) out += disc(rings[i][0], rings[i][1], SHARE[rings[i][1]]);
      out += disc(s[0], HOT, 0.38);
      out += lead(1.42, 1.05, 32, vi ? "nước biển lạnh" : "cold sea water");
      if (rings.length) out += lead((rings[0][0] + (rings[1] ? rings[1][0] : s[0])) / 2, 0.62, 82, "anhydrite", vi ? "từ muối của biển" : "from salts of the sea");
      if (rings.length > 1) {
        out += lead((rings[1][0] + rings[2][0]) / 2, 0.1, 132, "sphalerite", vi ? "lạnh hơn, tới 250 °C" : "colder, up to 250 °C");
        out += lead((rings[2][0] + s[0]) / 2, -0.42, 182, "chalcopyrite", vi ? "khoảng 350 °C" : "about 350 °C");
      }
      return out + lead(s[0] * 0.55, -1.05, 232, vi ? "tia nước nóng" : "hot jet");
    }
  };
})());
