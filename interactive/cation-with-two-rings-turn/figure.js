/* O3, chapter 10: the diphenylmethyl cation in space. See figure.yaml. The first 13 atoms are the carbon atoms, with the middle one first. */
chbFigure("cation-with-two-rings-turn", (function () {
  var S = chbSpace, W = 440, H = 330, BLUE = "#1D4ED8", RAD = Math.PI / 180;
  var ION = {
    atoms: [["C", 0, -1.089, 0], ["C", 1.332, -0.469, 0.025], ["C", 1.56, 0.75, 0.673], ["C", 2.84, 1.31, 0.701], ["C", 3.903, 0.652, 0.088], ["C", 3.69, -0.569, -0.549], ["C", 2.41, -1.13, -0.576], ["C", -1.332, -0.469, -0.025],
      ["C", -2.41, -1.13, 0.576], ["C", -3.69, -0.569, 0.549], ["C", -3.903, 0.652, -0.088], ["C", -2.84, 1.31, -0.701], ["C", -1.56, 0.75, -0.673], ["H", 0, -2.177, 0], ["H", 0.746, 1.271, 1.172], ["H", 3.005, 2.258, 1.206],
      ["H", 4.899, 1.087, 0.11], ["H", 4.519, -1.087, -1.024], ["H", 2.262, -2.082, -1.079], ["H", -2.262, -2.082, 1.079], ["H", -4.519, -1.087, 1.024], ["H", -4.899, 1.087, -0.11], ["H", -3.005, 2.258, -1.206], ["H", -0.746, 1.271, -1.172]],
    bonds: [[0, 1, 1], [0, 7, 1], [1, 2, 2], [2, 3, 1], [3, 4, 2], [4, 5, 1], [5, 6, 2], [6, 1, 1], [7, 8, 2], [8, 9, 1], [9, 10, 2], [10, 11, 1], [11, 12, 2], [12, 7, 1], [0, 13, 1], [2, 14, 1],
      [3, 15, 1], [4, 16, 1], [5, 17, 1], [6, 18, 1], [8, 19, 1], [9, 20, 1], [10, 21, 1], [11, 22, 1], [12, 23, 1]],
  };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = Math.asin(Math.min(1, Math.abs(Math.cos(v.turn * RAD) * Math.cos(v.tilt * RAD)))) / RAD;
      return { view: a, say: a >= 55 ? "open" : a <= 15 ? "edge" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 154, scale: 24.5 }, c = S.place(xyz(ION.atoms[0]), o), x = c.x + 15, y = c.y - 15;
      // The sign of the charge stays beside the middle atom and in front of all balls.
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(S.molecule(ION, o, t.f2)) + '<circle class="bg" r="7.5" cx="' + t.f2(x) + '" cy="' + t.f2(y) +
        '"/><circle r="7.5" fill="none" stroke-width="1.6" ' + ink("stroke", BLUE) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/><path fill="none" stroke-width="1.6" ' + ink("stroke", BLUE) +
        ' d="M' + t.f2(x - 4) + " " + t.f2(y) + "h8M" + t.f2(x) + " " + t.f2(y - 4) + 'v8"/>' + text("lab", W / 2, 322, t.lang === "vi" ? "vị trí tính bằng trường lực" : "places computed with a force field");
    },
  };
  function xyz(a) { return [a[1], a[2], a[3]]; }
})());
