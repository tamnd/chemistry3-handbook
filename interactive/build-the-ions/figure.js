/* S14, chapter 2: atoms with their outer rings. The reader moves the electrons of the metal one by one to the free places of
   the non-metal. The numbers are in figure.yaml. The still twin is figs/S14/s14-02-four-ways-to-give.py. */
chbFigure("build-the-ions", (function () {
  var W = 420, H = 190, Y = 84, R = 40, OUT = "#B45309", MINUS = "#1D4ED8", PLUS = "#BE123C";
  /* each atom: symbol, x, metal or not, the angles that stay, the angles that leave or are free */
  var SEVEN = [101, 79, 11, -11, -79, -101];
  var PAIRS = [
    { atoms: [["Na", 130, 1, [], [0]], ["Cl", 290, 0, SEVEN.concat([168]), [192]]], way: [[0, 0, 1, 0]], formula: "NaCl" },
    { atoms: [["Mg", 130, 1, [], [30, -30]], ["O", 290, 0, SEVEN, [150, 210]]], way: [[0, 0, 1, 0], [0, 1, 1, 1]], formula: "MgO" },
    { atoms: [["F", 70, 0, [101, 79, 169, 191, -79, -101, 12], [-12]], ["Ca", 210, 1, [], [180, 0]], ["F", 350, 0, SEVEN.concat([168]), [192]]],
      way: [[1, 0, 0, 0], [1, 1, 2, 0]], formula: "CaF₂" },
    { atoms: [["K", 70, 1, [], [0]], ["O", 210, 0, [118, 90, 62, -62, -90, -118], [180, 0]], ["K", 350, 1, [], [180]]],
      way: [[0, 0, 1, 0], [2, 0, 1, 1]], formula: "K₂O" },
  ];
  function soft(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function at(atom, a) { return [atom[1] + R * Math.cos(a * Math.PI / 180), Y - R * Math.sin(a * Math.PI / 180)]; }
  function dot(p, moved) {
    var x = p[0].toFixed(1), y = p[1].toFixed(1);
    return '<circle cx="' + x + '" cy="' + y + '" r="6" fill="' + MINUS + '"/><line x1="' + (p[0] - 3).toFixed(1) + '" x2="' + (p[0] + 3).toFixed(1) + '" y1="' + y + '" y2="' + y +
      '" stroke="#fff" stroke-width="1.6"/>' + (moved ? '<circle cx="' + x + '" cy="' + y + '" r="9" fill="none" stroke-width="2" ' + soft("stroke", OUT) + "/>" : "");
  }
  function charge(n) { return n === 0 ? "" : (Math.abs(n) > 1 ? Math.abs(n) : "") + (n > 0 ? "+" : "\u2212"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = PAIRS[v.pair - 1], n = Math.min(v.moved, p.way.length);
      return { n: n, metal: n, other: -n, sum: 0, say: n === 0 ? "start" : n < p.way.length ? "half" : "done" };
    },
    draw: function (v, m, t) {
      var p = PAIRS[v.pair - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], q = p.atoms.map(function () { return 0; }), gone = {}, come = {};
      p.way.slice(0, m.n).forEach(function (w) { gone[w[0] + "." + w[1]] = 1; come[w[2] + "." + w[3]] = 1; q[w[0]]++; q[w[2]]--; });
      p.atoms.forEach(function (a, i) {
        out.push('<circle class="tick" cx="' + a[1] + '" cy="' + Y + '" r="' + R + '" fill="none" stroke-dasharray="4 4"/>');
        out.push('<text class="lab" x="' + a[1] + '" y="' + (Y + 5) + '" text-anchor="middle">' + a[0] + "</text>");
        a[3].forEach(function (g) { out.push(dot(at(a, g))); });
        a[4].forEach(function (g, k) {
          var c = at(a, g), key = i + "." + k;
          if (a[2] ? !gone[key] : come[key]) out.push(dot(c, true));
          else out.push('<circle cx="' + c[0].toFixed(1) + '" cy="' + c[1].toFixed(1) + '" r="6" fill="none" stroke-width="1.4" stroke-dasharray="3 2" ' + soft("stroke", OUT) + "/>");
        });
        if (q[i]) out.push('<text class="lab" font-weight="bold" ' + soft("fill", q[i] > 0 ? PLUS : MINUS) + ' x="' + (a[1] + 34) + '" y="' + (Y - 42) + '" text-anchor="start">' + charge(q[i]) + "</text>");
      });
      if (m.say === "done") out.push('<text class="lab" x="' + W / 2 + '" y="168" text-anchor="middle">' + (t.lang === "vi" ? "Công thức: " : "The formula: ") + p.formula + "</text>");
      return out.join("");
    },
  };
})());
