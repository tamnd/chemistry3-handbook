/* I1, chapter 11: the four acids of chlorine as balls and sticks that turn; see figure.yaml. The places are those of `oxoacid` in
   figs/I1/_i1_11.py: the corners of a tetrahedron round the chlorine. */
chbFigure("four-acids", (function () {

  var S = chbSpace, W = 460, H = 250, NAME = ["HClO", "HClO₂", "HClO₃", "HClO₄"], PKA = [7.55, 1.98, -2.7, -10];
  var EN = ["hypochlorous acid", "chlorous acid", "chloric acid", "perchloric acid"];
  var ATOMS = [["Cl", 0, 0, 0], ["O", 1.556, -0.55, 0], ["H", 2.106, 0.249, 0], ["O", 0, 1.45, 0], ["O", -0.684, -0.483, 1.184], ["O", -0.684, -0.483, -1.184]];
  var BONDS = [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1]], FREE = [[0, 1, 0], [-0.471, -0.333, 0.816], [-0.471, -0.333, -0.816]];
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { oxygens: v.bare + 1, lone: 3 - v.bare, pka: PKA[v.bare], say: ["none", "one", "two", "three"][v.bare] }; },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 128, scale: 50 }, parts;
      parts = S.molecule({ atoms: ATOMS.slice(0, 3 + v.bare), bonds: BONDS.slice(0, 2 + v.bare) }, o, t.f2);
      FREE.slice(v.bare).forEach(function (d) { parts.push(S.lobe([0, 0, 0], d, o, t.f2, 2)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + text("lab", 358, 104, NAME[v.bare], "start") +
        text("num", 358, 122, EN[v.bare], "start") + text("num", 358, 140, "pKₐ " + (v.bare > 1 ? "≈ " : "") + t.num(PKA[v.bare], v.bare > 2 ? 0 : v.bare > 1 ? 1 : 2), "start");
    },
  };
})());
