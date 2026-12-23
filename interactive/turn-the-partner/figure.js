/* P4, chapter 7: nitrogen monoxide flies at a molecule of ozone that the reader turns; see figure.yaml. On the left the pair from the side,
   on the right the ozone as the nitrogen sees it. */
chbFigure("turn-the-partner", (function () {

  var S = chbSpace, W = 460, H = 236, TOUCH = 3.0, Y = 112;       // TOUCH: two balls touch when their centres are 0.30 nm apart
  // the places of structures/ozone.yaml, from the middle of the three atoms
  var OZONE = [[1.0885, 0.2232, 0], [0, -0.4465, 0], [-1.0885, 0.2232, 0]], BONDS = [[0, 1, 1], [1, 2, 2]];
  var NITRIC = { atoms: [["N", 0, 0, 0], ["O", -1.15077, 0, 0]], bonds: [[0, 1, 2]] };
  function mol(ps) { return { atoms: ps.map(function (p) { return ["O", p[0], p[1], p[2]]; }), bonds: BONDS }; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  // how far the nitrogen is from the middle of ozone when it touches the ball at p, on a straight way along x
  function touch(p) { return Math.sqrt(TOUCH * TOUCH - p[1] * p[1] - p[2] * p[2]) - p[0]; }
  // first the turn about the upright axis, then the tilt in the plane of the picture, so that each side of ozone can come to the front
  function turned(v) {
    var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180;
    return OZONE.map(function (p) {
      var x = p[0] * Math.cos(a) + p[2] * Math.sin(a), z = p[2] * Math.cos(a) - p[0] * Math.sin(a);
      return [x * Math.cos(b) - p[1] * Math.sin(b), x * Math.sin(b) + p[1] * Math.cos(b), z];
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var far = turned(v).map(touch), end = 100 * Math.max(far[0], far[2]), mid = 100 * far[1];
      return { end: end, mid: mid, say: end > mid ? (end - mid > 30 ? "good" : "close") : "bad" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", ps = turned(v), out = [], near = m.say === "bad" ? "#64748B" : "#B45309";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", 116, 20, vi ? "nhìn từ bên cạnh" : "from the side"), text("lab", 356, 20, vi ? "như nitơ nhìn thấy" : "as the nitrogen sees it"));
      out.push('<line class="ref" x1="8" y1="' + Y + '" x2="236" y2="' + Y + '"/>', '<line class="axis" x1="250" y1="34" x2="250" y2="200"/>');
      out.push(S.paint(S.molecule(NITRIC, { turn: 0, tilt: 0, cx: 62, cy: Y, scale: 32 }, t.f2)));
      out.push('<polyline class="axis" fill="none" points="82,' + Y + " 104," + Y + '"/><polyline class="axis" fill="none" points="98,' + (Y - 4) + " 104," + Y + " 98," + (Y + 4) + '"/>');
      out.push(S.paint(S.molecule(mol(ps), { turn: 0, tilt: 0, cx: 178, cy: Y, scale: 32 }, t.f2)));
      out.push(text("num", 50, 190, vi ? "NO, nitơ đi trước" : "NO, nitrogen in front"), text("num", 178, 190, "ozone"));
      out.push('<circle class="ref" fill="none" cx="356" cy="' + Y + '" r="66"/>');
      out.push(S.paint(S.molecule(mol(ps.map(function (p) { return [p[2], p[1], -p[0]]; })), { turn: 0, tilt: 0, cx: 356, cy: Y, scale: 38 }, t.f2)));
      out.push('<path fill="none" stroke="' + near + '" stroke-width="2.4" d="M350 ' + Y + "h12M356 " + (Y - 6) + 'v12"/>');
      out.push(text("lab", 230, 224, m.say === "bad" ? (vi ? "nguyên tử giữa bị chạm trước" : "the middle atom is touched first") : (vi ? "một nguyên tử ở đầu bị chạm trước" : "an end atom is touched first")));
      return out.join("");
    },
  };
})());
