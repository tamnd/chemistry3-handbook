/* P9, chapter 10: road two of a ketone, in four steps; see figure.yaml. The still picture is figs/P9/p9-10-roads.py (road_two). */
chbFigure("road-two", (function () {
  var W = 420, H = 240, INK = "#374151", RED = "#BE123C", OXY = "#B91C1C", BLUE = "#1D4ED8", HOT = "#15803D";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>"; }
  function atom(p, s, hex) { return '<text class="lab" x="' + p[0] + '" y="' + (p[1] + 5) + '" text-anchor="middle" style="font-size:15px;' + ink("fill", hex || (s === "O" ? OXY : INK)) + '">' + s + "</text>"; }
  function bond(a, b, k, ga, gb, hex) {
    var dx = b[0] - a[0], dy = b[1] - a[1], l = Math.sqrt(dx * dx + dy * dy), u = dx / l, w = dy / l, out = "", i, d;
    for (i = 0; i < k; i += 1) {
      d = (i - (k - 1) / 2) * 5;
      out += '<line x1="' + (a[0] + ga * u - d * w).toFixed(1) + '" y1="' + (a[1] + ga * w + d * u).toFixed(1) + '" x2="' + (b[0] - gb * u - d * w).toFixed(1) + '" y2="' + (b[1] - gb * w + d * u).toFixed(1) + '" style="stroke-width:1.8;' + (hex ? "stroke-dasharray:4 3;" : "") + ink("stroke", hex || INK) + '"/>';
    }
    return out;
  }
  function dot(x, y) { return '<circle cx="' + x + '" cy="' + y + '" r="4" style="' + ink("fill", RED) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n);
      return { pieces: n < 2 ? 1 : 2, big: n < 2 ? 5 : 3, say: ["ring", "moved", "cut", "end"][n] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.n), s = n > 1 ? 60 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var me = [86, 164], c = [136, 134], o = [136, 76], a = [186, 164], b = [238 + s, 134], g = [238 + s, 76], h = [[204, 46], [170, 46], [170, 46], [214, 190]][n];
      out.push(atom(me, "CH₃"), atom(c, "C"), atom(o, "O"), atom(a, n < 2 ? "CH₂" : n === 2 ? "CH₂" : "CH₃"), atom(b, "CH₂"), atom(g, "CH₂"));
      out.push(bond(me, c, 1, 19, 10), bond(c, o, n === 0 || n === 3 ? 2 : 1, 12, 12), bond(c, a, n === 2 ? 2 : 1, 10, 19));
      if (n < 2) out.push(bond(a, b, 1, 19, 20, n === 1 ? RED : ""));
      out.push(bond(b, g, n < 2 ? 1 : 2, 12, 12));
      if (n < 3) out.push(atom(h, "H", HOT));
      if (n === 0) out.push(bond(h, g, 1, 9, 16), bond(o, h, 1, 11, 10, HOT));
      if (n === 1 || n === 2) out.push(bond(o, h, 1, 11, 9));
      if (n === 1) out.push(dot(136, 152), dot(266, 77));
      if (n < 2) out.push(word(186, 190, "α", BLUE), word(270, 140, "β", BLUE), word(262, 58, "γ", BLUE));
      out.push(n === 0 ? word(180, 226, vi ? "pentan-2-on, bị kích thích" : "pentan-2-one, excited") : n === 1 ? word(180, 226, vi ? "một gốc đôi" : "a biradical") : word(140, 226, n === 2 ? (vi ? "một enol" : "an enol") : (vi ? "aceton" : "acetone")));
      if (n > 1) out.push(word(298, 226, vi ? "ethen" : "ethene"));
      return out.join("");
    },
  };
})());
