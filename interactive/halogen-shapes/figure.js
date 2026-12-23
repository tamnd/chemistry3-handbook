/* I1, chapter 11: four molecules of two halogens with their lone pairs, which can be taken away; see figure.yaml. `at` holds the
   directions of the bonds and then those of the lone pairs. */
chbFigure("halogen-shapes", (function () {

  var S = chbSpace, W = 460, H = 270, NAME = ["ClF", "ClF₃", "BrF₅", "IF₇"], BOND = 1.55;
  var SET = [{ mid: "Cl", bonds: 1, at: [[-1, 0, 0], [0.333, 0.886, 0.322], [0.333, -0.722, 0.606], [0.333, -0.164, -0.929]] },
    { mid: "Cl", bonds: 3, at: [[-0.766, 0, 0.643], [0, 1, 0], [0, -1, 0], [0.94, 0, 0.342], [-0.174, 0, -0.985]] },
    { mid: "Br", bonds: 5, at: [[0, -1, 0], [0, 0, 1], [1, 0, 0], [0, 0, -1], [-1, 0, 0], [0, 1, 0]] },
    { mid: "I", bonds: 7, at: [[0, 1, 0], [0, -1, 0], [0.342, 0, 0.94], [0.999, 0, -0.035], [0.276, 0, -0.961], [-0.829, 0, -0.559], [-0.788, 0, 0.616]] }];
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = SET[v.which], q = s.at.length - s.bonds;
      return { bonds: s.bonds, lone: q, pairs: s.at.length, say: v.lone || !q ? ["line", "tee", "pyramid", "ring"][v.which] : "hidden" };
    },
    draw: function (v, m, t) {
      var s = SET[v.which], o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 135, scale: 56 }, parts, mol = { atoms: [[s.mid, 0, 0, 0]], bonds: [] };
      s.at.slice(0, s.bonds).forEach(function (d, i) { mol.atoms.push(["F", BOND * d[0], BOND * d[1], BOND * d[2]]); mol.bonds.push([0, i + 1, 1]); });
      parts = S.molecule(mol, o, t.f2);
      if (v.lone) s.at.slice(s.bonds).forEach(function (d) { parts.push(S.lobe([0, 0, 0], d, o, t.f2, 2)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) + text("lab", 372, 132, NAME[v.which], "start");
    },
  };
})());
