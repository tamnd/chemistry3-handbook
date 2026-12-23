/* A2, chapter 1: the wall of the nine suspects of bottle A and the four clues, in any order. A clue strikes a card out, and the card
   turns grey. The drawings are those of the records in structures/. The still picture is figs/A2/a2-01-nine-to-one.py. */
chbFigure("nine-to-one", (function () {
  var W = 420, H = 330, OXYGEN = "#C30503", CROSS = "#BE123C", GREY = "#6B7280";
  var NAMES = ["propanal", "propanone", "prop-1-en-1-ol", "prop-1-en-2-ol", "prop-2-en-1-ol", "methoxyethene", "cyclopropanol", "oxetane", "2-methyloxirane"];
  var KEYS = ["carbon", "band", "wide", "proton"];
  var OUT = { carbon: [1, 3, 4, 5, 6, 9], band: [3, 4, 5, 6, 7, 8, 9], wide: [3, 4, 5, 7], proton: [1, 3, 4, 5, 6, 7, 8, 9] };
  // the atoms in bond lengths, the bonds (from, to, order), the oxygen atom and its hydrogen atoms
  var NINE = [
    { at: [[-1.3, 0.25], [-0.43, -0.25], [0.43, 0.25], [1.3, -0.25]], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2]], o: 3, h: 0 },
    { at: [[-0.87, 0.75], [0.0, 0.25], [0.87, 0.75], [0.0, -0.75]], bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 2]], o: 3, h: 0 },
    { at: [[-1.32, 0.09], [-0.4, -0.3], [0.4, 0.3], [1.32, -0.09]], bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1]], o: 3, h: 1 },
    { at: [[-0.87, 0.75], [0.0, 0.25], [0.0, -0.75], [0.87, 0.75]], bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 2]], o: 2, h: 1 },
    { at: [[-1.32, 0.09], [-0.4, -0.3], [0.4, 0.3], [1.32, -0.09]], bonds: [[0, 1, 2], [1, 2, 1], [2, 3, 1]], o: 3, h: 1 },
    { at: [[-1.32, 0.09], [-0.4, -0.3], [0.4, 0.3], [1.32, -0.09]], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 2]], o: 1, h: 0 },
    { at: [[0.93, 0.0], [-0.07, 0.0], [-0.93, -0.5], [-0.93, 0.5]], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 1, 1]], o: 0, h: 1 },
    { at: [[0.71, 0.0], [0.0, -0.71], [-0.71, 0.0], [0.0, 0.71]], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 0, 1]], o: 2, h: 0 },
    { at: [[0.93, 0.0], [-0.07, 0.0], [-0.93, -0.5], [-0.93, 0.5]], bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 1, 1]], o: 3, h: 0 }

  ];

  function crosses(v, n) { return KEYS.reduce(function (s, k) { return s + (v[k] && OUT[k].indexOf(n) >= 0 ? 1 : 0); }, 0); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var used = KEYS.reduce(function (s, k) { return s + v[k]; }, 0), all = NINE.map(function (_, i) { return crosses(v, i + 1); });
      var left = all.filter(function (k) { return k === 0; }).length, once = all.filter(function (k) { return k === 1; }).length;
      return { left: left, once: once, all: all, say: !used ? "start" : left > 1 ? "some" : once ? "weak" : "safe" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], w = 132, h = 102;
      function text(x, y, s, size, colour) {
        out.push('<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="middle" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>");
      }
      NINE.forEach(function (d, i) {
        var x = 12 + w * (i % 3), y = 10 + 105 * Math.floor(i / 3), k = m.all[i], last = !k && m.left === 1, cx = x + w / 2 - (d.h ? 5 : 0), cy = y + 44, size = 27;
        out.push('<rect x="' + (x + 2) + '" y="' + y + '" width="' + (w - 4) + '" height="' + (h - 4) + '" rx="5" fill="' + (last ? "#0F6868" : GREY) + '" fill-opacity="' + (k ? 0.25 : last ? 0.12 : 0.02) +
          '" stroke="' + (last ? "#0F6868" : GREY) + '" stroke-width="' + (last ? 2.6 : 1) + '"/>');
        var path = "";
        d.bonds.forEach(function (b) {
          var p = d.at[b[0]], q = d.at[b[1]], ux = q[0] - p[0], uy = q[1] - p[1], s0 = b[0] === d.o ? 0.32 : 0, s1 = b[1] === d.o ? 0.68 : 1;
          for (var j = 0; j < b[2]; j++) {
            var side = b[2] === 1 ? 0 : 0.075 * (2 * j - 1);
            path += "M" + t.f2(cx + size * (p[0] + s0 * ux - side * uy)) + " " + t.f2(cy + size * (p[1] + s0 * uy + side * ux)) +
              "L" + t.f2(cx + size * (p[0] + s1 * ux - side * uy)) + " " + t.f2(cy + size * (p[1] + s1 * uy + side * ux));
          }
        });
        out.push('<path class="line"' + (k ? ' style="stroke:' + GREY + '"' : "") + ' d="' + path + '"/>');
        var o = d.at[d.o];
        text(cx + size * o[0] + (d.h ? 5 : 0), cy + size * o[1] + 5, d.h ? "OH" : "O", 14, k ? GREY : OXYGEN);
        text(x + 13, y + 16, i + 1, 12, GREY);
        text(x + w / 2, y + 90, NAMES[i], 12, k ? GREY : null);
        for (var j = 0; j < k; j++) {
          var a = x + w - 13 - 14 * j, b = y + 12;
          out.push('<path d="M' + (a - 4) + " " + (b - 4) + "l8 8m0 -8l-8 8" + '" fill="none" stroke="' + CROSS + '" stroke-width="2.2" stroke-linecap="round"/>');
        }
      });
      return out.join("");
    },
  };
})());
