/* T4, chapter 10: ethene as balls and sticks with the cloud of its second bond above and below the plate. The reader looks from the place of a partner. */
chbFigure("ethene-in-the-round", (function () {
  var S = chbSpace, W = 440, H = 270, GREEN = "#0F6868";
  // Angstroms. The plate is the plane y = 0; C=C 1.339, C-H 1.086, angle H-C-H 117.4 degrees.
  var MOL = { atoms: [["C", -0.6695, 0, 0], ["C", 0.6695, 0, 0], ["H", -1.2337, 0, 0.9279], ["H", -1.2337, 0, -0.9279], ["H", 1.2337, 0, 0.9279], ["H", 1.2337, 0, -0.9279]],
    bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]] };
  var AXES = [1.25, 0.6, 0.72], HIGH = 0.92;

  // The outline of a cloud on the page: the shadow of an ellipsoid is an ellipse.
  function cloud(sign, o, f2) {
    var e = [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map(function (u) { return S.view(u, o.turn, o.tilt); }), a = 0, b = 0, c = 0, k, s;
    for (k = 0; k < 3; k++) { s = AXES[k] * AXES[k]; a += s * e[k][0] * e[k][0]; b += s * e[k][0] * e[k][1]; c += s * e[k][1] * e[k][1]; }
    var mid = (a + c) / 2, d = Math.hypot((a - c) / 2, b), p = S.place([0, sign * HIGH, 0], o), size = o.scale * p.f, deg = -0.5 * Math.atan2(2 * b, a - c) * 180 / Math.PI;
    return { z: p.z, svg: '<ellipse rx="' + f2(size * Math.sqrt(mid + d)) + '" ry="' + f2(size * Math.sqrt(Math.max(mid - d, 0))) + '" transform="translate(' + f2(p.x) + " " + f2(p.y) + ") rotate(" + f2(deg) +
      ')" fill="' + GREEN + '" fill-opacity="0.3" stroke="' + GREEN + '" stroke-width="1.2"/>' };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var angle = Math.abs(v.tilt), near = MOL.atoms.filter(function (a) { return a[0] === "H" && S.view([a[1], a[2], a[3]], v.turn, v.tilt)[2] > 0.5; }).length;
      return { angle: angle, near: near, say: angle >= 60 ? "over" : angle <= 25 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 128, scale: 58 };
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += S.paint(S.molecule(MOL, o, t.f2).concat([cloud(1, o, t.f2), cloud(-1, o, t.f2)]));
      return out + '<text class="lab" text-anchor="middle" x="' + W / 2 + '" y="258" style="font-size:13px">' + (vi ? "màu xanh: đám mây electron của liên kết thứ hai" : "green: the electron cloud of the second bond") + "</text>";
    }
  };
})());
