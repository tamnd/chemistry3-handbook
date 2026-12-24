/* B1, chapter 4: the six atoms of one link of ubiquitin, residues 24 and 25 (1UBQ), in Å; the H is computed. See figure.yaml. */
chbFigure("flat-six", (function () {
  var S = chbSpace, W = 440, H = 320;
  // the card lies in the plane of the page at the start: CA, C, O of residue 24, then N, H, CA of residue 25
  var LINK = {
    atoms: [["C", -1.907, 0, 0.001], ["C", -0.501, 0.546, -0.01], ["O", -0.282, 1.781, 0.009], ["N", 0.48, -0.343, 0], ["H", 0.229, -1.321, 0.008], ["C", 1.907, 0, -0.001]],
    bonds: [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 1], [3, 5, 1]]
  };
  var CARD = [[-1.907, 0, 0.001], [-0.28, 2.05, 0], [1.907, 0, -0.001], [0.28, -2.05, 0]];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180;
      var open = Math.asin(Math.min(1, Math.abs(Math.cos(a) * Math.cos(b)))) * 180 / Math.PI, far = 0;
      LINK.atoms.forEach(function (p) { far = Math.max(far, Math.abs(p[3])); });
      return { open: open, away: far, say: open < 10 ? "edge" : open > 60 ? "face" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 58 };
      var card = CARD.map(function (p) { var q = S.place(p, o); return t.f2(q.x) + "," + t.f2(q.y); }).join(" ");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><polygon points="' + card +
        '" fill="#0F6868" fill-opacity="0.16" stroke="#0F6868" stroke-width="1.5"/>' + S.paint(S.molecule(LINK, o, t.f2));
    }
  };
})());
