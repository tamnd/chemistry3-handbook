/* I1, chapter 12: the lone pair of xenon hexafluoride walks from one face of the octahedron to the next. See figure.yaml. */
chbFigure("xef6-restless", (function () {
  var S = chbSpace, W = 440, H = 250, WALL = 4.5, R = 0.008314462618, LONG = 1.89, BEND = 15, RAD = Math.PI / 180;
  var SIX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]], FACE = Math.acos(1 / Math.sqrt(3));
  var UP = "#0284C7", MARK = "#0F6868", HOT = "#BE123C", X0 = 262, X1 = 428, FOOT = 206, TOP = 34, MAX = 6;
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function height(way) { var s = Math.sin(Math.PI * way / 100); return WALL * s * s; }
  function X(way) { return X0 + (X1 - X0) * way / 100; }
  function Y(e) { return FOOT - (FOOT - TOP) * e / MAX; }

  // The lone pair turns in the plane of z and of the line between x and y, and each near bond bends away from it.
  function shape(way) {
    var a = (1 - way / 50) * (Math.PI / 2 - FACE), d = [Math.cos(a) * Math.SQRT1_2, Math.cos(a) * Math.SQRT1_2, Math.sin(a)];
    var atoms = [["Xe", 0, 0, 0]].concat(SIX.map(function (u) {
      var c = u[0] * d[0] + u[1] * d[1] + u[2] * d[2], s = Math.sqrt(1 - c * c), b = BEND * RAD * Math.max(0, c) * Math.sqrt(3);
      return ["F"].concat(u.map(function (x, k) { return LONG * (Math.cos(b) * x - Math.sin(b) * (d[k] - c * x) / s); }));
    }));
    return { d: d, m: { atoms: atoms, bonds: SIX.map(function (u, i) { return [0, i + 1, 1]; }) } };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = height(v.way), rt = R * v.temp;
      return { height: e, rt: rt, share: 100 * Math.exp(-e / rt), say: v.way <= 10 || v.way >= 90 ? "valley" : e <= 2 * rt ? "easy" : "hard" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = shape(v.way), o = { turn: -68, tilt: -36, cx: 122, cy: 134, scale: 43 }, curve = [], i;
      var parts = S.molecule(g.m, o, t.f2).concat([S.lobe(g.d.map(function (x) { return 0.3 * x; }), g.d, o, t.f2, 2)]);
      for (i = 0; i <= 100; i += 2) curve.push((i ? "L" : "M") + X(i).toFixed(1) + " " + Y(height(i)).toFixed(1));
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', S.paint(parts)];
      for (i = 0; i <= 6; i += 2) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + Y(i).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push(word(X0 - 6, Y(i) + 4, String(i), "end", "num"));
      }
      out.push(word(X0 - 14, TOP - 14, "kJ/mol", "start", "num"));
      out.push('<line x1="' + X0 + '" y1="' + Y(m.rt).toFixed(1) + '" x2="' + X1 + '" y2="' + Y(m.rt).toFixed(1) + '" style="stroke-width:1.8;stroke-dasharray:6 3;' + ink("stroke", HOT) + '"/>');
      out.push(word(X1, Y(m.rt) - 5, "RT", "end"));
      out.push('<path d="' + curve.join("") + '" style="fill:none;stroke-width:2.4;' + ink("stroke", UP) + '"/>');
      out.push('<circle cx="' + X(v.way).toFixed(1) + '" cy="' + Y(m.height).toFixed(1) + '" r="6.5" style="' + ink("fill", MARK) + '"/>');
      out.push(word((X0 + X1) / 2, FOOT + 18, vi ? "đường đi của cặp electron riêng" : "way of the lone pair", "middle"));
      return out.join("");
    }
  };
})());
