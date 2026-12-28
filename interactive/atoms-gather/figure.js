/* P9, chapter 13: photon, electron in the trap, silver ion, atom, and again. A sketch with six loose ions; see figure.yaml. */
chbFigure("atoms-gather", (function () {
  var W = 460, H = 300, BLUE = "#1D4ED8", ION = "#475569", TRAP = "#B45309", SILVER = "#6B7280", VIOLET = "#4338CA";
  var LOOSE = [[214, 226], [92, 196], [150, 246], [66, 116], [210, 150], [132, 90]], SPOTS = [[274, 112], [298, 126], [276, 138], [298, 100]];
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function disc(x, y, r, color, k, s) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="fill:' + ink(color) + ";fill-opacity:" + k + ";stroke:" + ink(color) + ';stroke-width:1.8"/>' + (s ? text("lab", x, y + 5, s) : ""); }
  function arrow(x0, y0, x1, y1, color, w) {
    var l = Math.sqrt((x1 - x0) * (x1 - x0) + (y1 - y0) * (y1 - y0)), u = (x1 - x0) / l, v = (y1 - y0) / l, a = x1 - 10 * u, b = y1 - 10 * v;
    return '<path d="M' + x0.toFixed(1) + " " + y0.toFixed(1) + "L" + a.toFixed(1) + " " + b.toFixed(1) + '" style="fill:none;stroke:' + ink(color) + ";stroke-width:" + w + '"/><path d="M' + (a - 5 * v).toFixed(1) + " " + (b + 5 * u).toFixed(1) + "L" + x1.toFixed(1) + " " + y1.toFixed(1) + "L" + (a + 5 * v).toFixed(1) + " " + (b - 5 * u).toFixed(1) + 'z" style="fill:' + ink(color) + '"/>';
  }
  function state(v) {
    var n = Math.round(v.step), weak = Math.round(v.light) === 2, odd = n % 2 === 1, atoms = weak ? (n > 0 && !odd ? 1 : 0) : Math.floor(n / 2);
    return { n: n, weak: weak, odd: odd, photons: Math.ceil(n / 2), atoms: atoms };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = state(v), say = s.n === 0 ? "start" : s.weak ? (s.odd ? (s.n > 1 ? "lost" : "electron") : "lonely") : s.odd ? "electron" : s.n === 8 ? "enough" : "atom";
      return { photons: s.photons, atoms: s.atoms, loose: 6 - s.atoms, say: say };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = state(v), i, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<rect x="36" y="64" width="292" height="208" style="fill:' + ink("#A3A380") + ';fill-opacity:0.2;stroke:' + ink(SILVER) + ';stroke-width:1.6"/>';
      out += '<circle cx="286" cy="120" r="38" style="fill:none;stroke:' + ink(TRAP) + ';stroke-width:2;stroke-dasharray:5 4"/>' + text("lab", 286, 178, vi ? "b\u1eaby" : "trap", "middle", TRAP);
      for (i = s.atoms; i < 6; i++) out += disc(LOOSE[i][0], LOOSE[i][1], 13, ION, 0.3, "+");
      for (i = 0; i < s.atoms; i++) out += disc(SPOTS[i][0], SPOTS[i][1], 12, SILVER, 0.75, "");
      if (s.odd) {
        out += arrow(120, 14, 168, 116, VIOLET, 3) + arrow(178, 118, 244, 118, BLUE, 2) + disc(SPOTS[s.atoms][0], SPOTS[s.atoms][1], 7, BLUE, 1, "") + text("lab", 176, 30, "photon " + s.photons, "start", VIOLET);
        out += '<path d="M' + LOOSE[s.atoms][0] + " " + (LOOSE[s.atoms][1] - 16) + "L" + (SPOTS[s.atoms][0] - 12) + " " + (SPOTS[s.atoms][1] + 24) + '" style="fill:none;stroke:' + ink(ION) + ';stroke-width:1.6;stroke-dasharray:3 4"/>';
      }
      [[ION, 0.3, vi ? "ion b\u1ea1c" : "silver ion", 13], [BLUE, 1, "electron", 7], [SILVER, 0.75, vi ? "nguy\u00ean t\u1eed b\u1ea1c" : "silver atom", 12]].forEach(function (k, j) { out += disc(356, 100 + 40 * j, k[3], k[0], k[1], j ? "" : "+") + text("lab", 374, 105 + 40 * j, k[2], "start"); });
      return out + text("lab", 182, 292, vi ? "m\u1ed9t h\u1ea1t, h\u00ecnh ph\u00e1c" : "one grain, a sketch");
    }
  };
})());
