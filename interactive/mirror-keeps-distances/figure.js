/* A2, chapter 12: the two hands of carvone, each with its own turn, and the six distances from the centre after each turn. See figure.yaml. */
chbFigure("mirror-keeps-distances", (function () {
  var S = chbSpace, W = 440, H = 320, MID = 4, SIX = [0, 6, 7, 9, 10, 2], KEYS = "abcdef", RED = "#BE123C", INK = "#5A6470";
  var ATOMS = [["C", 4.132, -1.21, -0.819], ["C", 2.787, -0.74, -0.364], ["C", 2.067, -1.339, 0.6], ["C", 0.696, -0.907, 1.033], ["C", 0, 0, 0],
    ["C", 0.973, 1.094, -0.457], ["C", 2.244, 0.49, -1.017], ["O", 2.857, 1.027, -1.937], ["C", -1.345, 0.503, 0.527], ["C", -2.444, -0.529, 0.594],
    ["C", -1.598, 1.773, 0.89]];
  var BONDS = [[0, 1, 1], [1, 2, 2], [1, 6, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [4, 8, 1], [5, 6, 1], [6, 7, 2], [8, 9, 1], [8, 10, 2]];
  var HANDS = [{ atoms: ATOMS, bonds: BONDS }, { atoms: ATOMS.map(function (a) { return [a[0], -a[1], a[2], a[3]]; }), bonds: BONDS }];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function turned(n, turn, tilt) { return HANDS[n].atoms.map(function (a) { return S.view(a.slice(1), turn, tilt); }); }
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turnr", y: "tiltr" },
    model: function (v) {
      var a = turned(0, v.turnr, v.tiltr), b = turned(1, v.turns, v.tilts), most = 0, sum = 0;
      SIX.forEach(function (i) { most = Math.max(most, Math.abs(far(a[i], a[MID]) - far(b[i], b[MID]))); });
      a.forEach(function (p, i) { sum += far(p, b[i]); });
      return { most: Math.round(1e6 * most) / 1e6, apart: sum / a.length, say: "all" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], names = ["<tspan font-style=\"italic\">R</tspan>", "<tspan font-style=\"italic\">S</tspan>"];
      [[v.turnr, v.tiltr], [v.turns, v.tilts]].forEach(function (w, n) {
        var o = { turn: w[0], tilt: w[1], cx: n ? 340 : 100, cy: 112, scale: 21 }, pieces, at = turned(n, w[0], w[1]);
        var c = S.place([0, 0, 0], o), small = 1;
        SIX.forEach(function (i) {                                     // a smaller picture when a letter would leave the page
          var p = S.place(HANDS[n].atoms[i].slice(1), o), dx = p.x - o.cx, dy = p.y - o.cy, l = Math.hypot(dx, dy) || 1;
          small = Math.min(small, ((dx < 0) === (n === 0) ? 90 - 17 * Math.abs(dx) / l : 200) / Math.max(Math.abs(dx), 1), (101 - 17 * Math.abs(dy) / l) / Math.max(Math.abs(dy), 1));
        });
        o.scale *= small;
        pieces = S.molecule(HANDS[n], o, t.f2);
        pieces.push({ z: c.z + 0.02, svg: '<circle cx="' + t.f2(c.x) + '" cy="' + t.f2(c.y) + '" r="11.5" fill="none" stroke-width="2.4" style="' + ink("stroke", RED) + '"/>' });
        SIX.forEach(function (i, k) {
          var p = S.place(HANDS[n].atoms[i].slice(1), o), from = k === 1 ? S.place(HANDS[n].atoms[SIX[2]].slice(1), o) : c;   // b keeps off the oxygen
          var dx = p.x - from.x, dy = p.y - from.y, l = Math.hypot(dx, dy) || 1;
          pieces.push({ z: 50, svg: '<circle class="bg" cx="' + t.f2(p.x + 17 * dx / l) + '" cy="' + t.f2(p.y + 17 * dy / l) + '" r="8" stroke-width="0.8" style="' + ink("stroke", INK) +
            '"/><text class="lab" x="' + t.f2(p.x + 17 * dx / l) + '" y="' + t.f2(p.y + 17 * dy / l + 4) + '" text-anchor="middle">' + KEYS.charAt(k) + "</text>" });
          out.push('<text class="lab" x="' + (120 + 58 * k) + '" y="' + (n ? 306 : 282) + '" text-anchor="middle">' + t.num(far(at[i], at[MID]), 2) + "</text>");
        });
        out.push(S.paint(pieces));
        out.push('<text class="lab" x="' + (n ? 340 : 100) + '" y="226" text-anchor="middle">(' + names[n] + ")</text>");
        out.push('<text class="lab" x="12" y="' + (n ? 306 : 282) + '">(' + names[n] + "), Å</text>");
      });
      SIX.forEach(function (i, k) { out.push('<text class="lab" x="' + (120 + 58 * k) + '" y="256" text-anchor="middle">' + KEYS.charAt(k) + "</text>"); });
      out.push('<line x1="12" x2="428" y1="263" y2="263" stroke-width="1" style="' + ink("stroke", INK) + '"/>');
      return out.join("");
    },
  };
})());
