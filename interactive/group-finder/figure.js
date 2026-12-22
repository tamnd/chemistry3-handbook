/* F4, chapter 9: aspirin, and the whole group of the atom where the reader stands. The numbers and the words are in figure.yaml.
   The still twin is figs/F4/f4-09-circle-the-groups.py. */
chbFigure("group-finder", (function () {
  var W = 400, H = 250, L = 54;
  // structures/aspirin.yaml: the places in units of one bond, and the lines
  var XY = [[2.542, -0.858], [1.799, -0.188], [2.008, 0.790], [0.848, -0.496], [0.105, 0.174], [0.314, 1.152], [-0.428, 1.822],
    [-1.379, 1.514], [-1.588, 0.536], [-0.846, -0.134], [-1.055, -1.112], [-0.313, -1.782], [-2.006, -1.420]];
  var BONDS = [[1, 2, 1], [2, 3, 2], [2, 4, 1], [4, 5, 1], [5, 6, 2], [6, 7, 1], [7, 8, 2], [8, 9, 1], [9, 10, 2], [10, 5, 1],
    [10, 11, 1], [11, 12, 2], [11, 13, 1]];
  var WORDS = { 3: "O", 4: "O", 12: "O", 13: "HO" };
  var PARTS = [{ atoms: [1], hex: "#475569" }, { atoms: [2, 3, 4], hex: "#B45309" }, { atoms: [5, 6, 7, 8, 9, 10], hex: "#475569" },
    { atoms: [11, 12, 13], hex: "#BE123C" }];
  var SAY = [null, "end", "ketone", "ketone", "ether", "ring", "ring", "ring", "ring", "ring", "ring", "acid", "acid", "alcohol"];

  function at(n) { return [W / 2 - 26 + L * XY[n - 1][0], H / 2 + 2 - L * XY[n - 1][1]]; }
  function part(n) { return PARTS.filter(function (g) { return g.atoms.indexOf(n) >= 0; })[0]; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(p, q, more) {
    return "<line " + more + ' x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { size: part(v.atom).atoms.length, say: SAY[v.atom] }; },
    draw: function (v, m, t) {
      var g = part(v.atom), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, q, u;
      BONDS.forEach(function (b) {
        if (g.atoms.indexOf(b[0]) >= 0 && g.atoms.indexOf(b[1]) >= 0)
          out.push(line(at(b[0]), at(b[1]), 'stroke-width="26" stroke-linecap="round" stroke-opacity="0.22" ' + ink("stroke", g.hex)));
      });
      if (g.atoms.length === 1) out.push("<circle " + ink("fill", g.hex) + ' fill-opacity="0.22" cx="' + at(1)[0].toFixed(1) + '" cy="' + at(1)[1].toFixed(1) + '" r="13"/>');
      BONDS.forEach(function (b) {
        p = at(b[0]); q = at(b[1]); u = [(q[0] - p[0]) / L, (q[1] - p[1]) / L];
        if (WORDS[b[0]]) p = [p[0] + 11 * u[0], p[1] + 11 * u[1]];
        if (WORDS[b[1]]) q = [q[0] - 11 * u[0], q[1] - 11 * u[1]];
        out.push(line(p, q, 'class="axis" stroke-width="1.6"'));
        if (b[2] === 2) {
          // the second line stands inside the ring, or beside the C=O
          var s = b[0] >= 5 && b[1] <= 10 ? 1 : -1, c = b[0] >= 5 && b[1] <= 10 ? 6 : 0;
          out.push(line([p[0] + 5 * s * u[1] + c * u[0], p[1] - 5 * s * u[0] + c * u[1]], [q[0] + 5 * s * u[1] - c * u[0], q[1] - 5 * s * u[0] - c * u[1]], 'class="axis" stroke-width="1.6"'));
        }
      });
      Object.keys(WORDS).forEach(function (n) {
        p = at(+n);
        out.push('<text class="lab" text-anchor="' + (n === "13" ? "end" : "middle") + '" ' + ink("fill", "#C2261D") + ' x="' + (p[0] + (n === "13" ? 5 : 0)).toFixed(1) + '" y="' + (p[1] + 4.5).toFixed(1) + '">' + WORDS[n] + "</text>");
      });
      p = at(v.atom);
      out.push('<circle fill="none" stroke-width="2.2" ' + ink("stroke", g.hex) + ' cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="10"/>');
      return out.join("");
    },
  };
})());
