/* P9, chapter 10: road one of a ketone, in three steps; see figure.yaml. The still picture is figs/P9/p9-10-roads.py (road_one). */
chbFigure("road-one", (function () {
  var W = 420, H = 210, INK = "#374151", RED = "#BE123C", OXY = "#B91C1C", LIGHT = "#6D28D9";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, a, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>"; }
  function atom(x, y, s) { return '<text class="lab" x="' + x + '" y="' + (y + 5) + '" text-anchor="middle" style="font-size:15px;' + ink("fill", s === "O" ? OXY : INK) + '">' + s + "</text>"; }
  // a bond of the order k with free space at both ends
  function bond(a, b, k, gap) {
    var dx = b[0] - a[0], dy = b[1] - a[1], l = Math.sqrt(dx * dx + dy * dy), u = dx / l, w = dy / l, out = "", i, d;
    for (i = 0; i < k; i += 1) {
      d = (i - (k - 1) / 2) * 5;
      out += '<line x1="' + (a[0] + gap * u - d * w).toFixed(1) + '" y1="' + (a[1] + gap * w + d * u).toFixed(1) + '" x2="' + (b[0] - gap * u - d * w).toFixed(1) + '" y2="' + (b[1] - gap * w + d * u).toFixed(1) + '" style="stroke-width:1.8;' + ink("stroke", INK) + '"/>';
    }
    return out;
  }
  function dot(x, y) { return '<circle cx="' + x + '" cy="' + y + '" r="4" style="' + ink("fill", RED) + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n);
      return { pieces: n + 1, single: n ? 2 : 0, say: ["taken", "two", "three"][n] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.n), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var c = [[190, 112], [175, 112], [205, 118]][n], o = [c[0], c[1] - 56], me = [[138, 142], [123, 142], [66, 142]][n], e = [[242, 142], [295, 142], [318, 142]][n], z = [e[0] + 54, 112];
      out.push(atom(me[0], me[1], "CH₃"), atom(c[0], c[1], "C"), atom(o[0], o[1], "O"), atom(e[0], e[1], "CH₂"), atom(z[0], z[1], "CH₃"));
      out.push(bond(c, o, n === 2 ? 3 : 2, 12), bond(e, z, 1, 19));
      if (n < 2) out.push(bond(me, c, 1, 17));
      if (n === 0) {
        out.push('<line x1="196" y1="116" x2="228" y2="134" style="stroke-width:1.8;stroke-dasharray:4 3;' + ink("stroke", RED) + '"/>');
        out.push('<line x1="60" y1="30" x2="118" y2="70" style="stroke-width:2.4;' + ink("stroke", LIGHT) + '"/><path d="M126 75 L113 72 L119 63 Z" style="' + ink("fill", LIGHT) + '"/>');
        out.push(word(54, 22, vi ? "một photon" : "a photon", "start", LIGHT));
        out.push(word(190, 190, vi ? "butan-2-on, bị kích thích" : "butan-2-one, excited"));
      }
      if (n === 1) {
        out.push(dot(c[0] + 15, c[1] + 1), dot(e[0] - 25, e[1]), word(148, 190, vi ? "gốc acetyl" : "acetyl radical"), word(320, 190, vi ? "gốc ethyl" : "ethyl radical"));
      }
      if (n === 2) {
        out.push(dot(me[0] + 25, me[1]), dot(e[0] - 25, e[1]), word(74, 190, vi ? "gốc methyl" : "methyl radical"), word(205, 190, vi ? "carbon monoxit" : "carbon monoxide"), word(342, 190, vi ? "gốc ethyl" : "ethyl radical"));
      }
      return out.join("");
    },
  };
})());
