/* O1, chapter 14: the ion of 4-bromobutan-1-ol, bent so that oxygen stands behind the carbon atom that holds bromine. The reader turns the model; the
   step on the right is drawn by the same program as the still picture. */
chbFigure("gate-four-shape", (function () {
  var S = chbSpace, W = 420, H = 190;
  var ION = { atoms: [["O", -1.845, 0.875, 0.027], ["C", -1.626, -0.352, 0.466], ["C", -0.438, -0.909, -0.347], ["C", 0.915, -0.279, -0.003],
    ["C", 0.954, 1.238, -0.165], ["Br", 2.867, 1.753, -0.222], ["H", -2.43, -1.094, 0.34], ["H", -1.363, -0.5, 1.525], ["H", -0.361, -1.987, -0.145],
    ["H", -0.621, -0.821, -1.428], ["H", 1.188, -0.539, 1.028], ["H", 1.667, -0.755, -0.645], ["H", 0.543, 1.785, 0.686], ["H", 0.55, 1.585, -1.119]],
    bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [1, 6, 1], [1, 7, 1], [2, 8, 1], [2, 9, 1], [3, 10, 1], [3, 11, 1], [4, 12, 1], [4, 13, 1]] };
  var STEP = '<path class="line" style="stroke-width:0.9" d="M13.2 -9.9L0 1M0 1L9.8 22.8M9.8 22.8L33.9 22.8M33.9 22.8L43.7 1M43.7 1L61.1 -5.4M86.8 -0.2L108.7 -0.2M105.4 -1.8L108.7 -0.2L105.4 1.4M132 -9.4L119.7 -0.5M119.7 -0.5L126.4 20.3M126.4 20.3L148.3 20.3M148.3 20.3L155 -0.5M155 -0.5L142.7 -9.4"/><path class="path" style="stroke-width:1" d="M26.4 -11.4L27.1 -11.8L27.8 -12.2L28.5 -12.4L29.2 -12.6L29.9 -12.6L30.5 -12.6L31.2 -12.5L31.9 -12.4L32.5 -12.2L33.2 -11.9L33.8 -11.5L34.4 -11.1L35 -10.7L35.6 -10.2L36.2 -9.7L36.8 -9.1L37.4 -8.5L37.9 -7.8L38.5 -7.2L39 -6.5L39.5 -5.8L40 -5L40.2 -4.8M51.8 -3.8L51.4 -4.8L51.1 -5.7L50.9 -6.5L50.7 -7.3L50.5 -8L50.4 -8.6L50.4 -9.1L50.3 -9.6L50.4 -10L50.5 -10.4L50.6 -10.7L50.8 -10.9L51 -11.1L51.3 -11.3L51.7 -11.4L52.1 -11.4L52.5 -11.4L53 -11.4L53.6 -11.3L54.2 -11.2L54.9 -11.1L55.6 -11L56.1 -10.8"/><path class="fill-a" d="M42.4 -1.3L41.1 -7.2L40.2 -4.8L37.6 -5ZM60.1 -9.8L55.1 -13.2L56.1 -10.8L54.1 -9.2Z"/><circle class="fill-ink" cx="25.9" cy="-12.1" r="0.93"/><circle class="fill-ink" cx="23.9" cy="-8.8" r="0.93"/><circle class="fill-ink" cx="23.3" cy="-21.7" r="0.93"/><circle class="fill-ink" cx="26" cy="-19" r="0.93"/><circle class="fill-ink" cx="11.2" cy="-19" r="0.93"/><circle class="fill-ink" cx="13.9" cy="-21.7" r="0.93"/><circle class="fill-ink" cx="74.8" cy="-11.7" r="0.93"/><circle class="fill-ink" cx="75.8" cy="-8" r="0.93"/><circle class="fill-ink" cx="64.2" cy="-13.4" r="0.93"/><circle class="fill-ink" cx="67.9" cy="-14.4" r="0.93"/><circle class="fill-ink" cx="71.2" cy="-2.1" r="0.93"/><circle class="fill-ink" cx="67.5" cy="-1.1" r="0.93"/><circle class="fill-ink" cx="142" cy="-20.7" r="0.93"/><circle class="fill-ink" cx="144.7" cy="-18" r="0.93"/><circle class="fill-ink" cx="129.9" cy="-18" r="0.93"/><circle class="fill-ink" cx="132.7" cy="-20.7" r="0.93"/><circle class="fill-ink" cx="195.3" cy="-1" r="0.93"/><circle class="fill-ink" cx="195.3" cy="2.8" r="0.93"/><circle class="fill-ink" cx="185.7" cy="-5.2" r="0.93"/><circle class="fill-ink" cx="189.5" cy="-5.2" r="0.93"/><circle class="fill-ink" cx="179.9" cy="2.8" r="0.93"/><circle class="fill-ink" cx="179.9" cy="-1" r="0.93"/><circle class="fill-ink" cx="189.5" cy="7.1" r="0.93"/><circle class="fill-ink" cx="185.7" cy="7.1" r="0.93"/><text x="18.6" y="-10.6" text-anchor="middle" font-size="10.6" fill="#C30503">O</text><text x="67.7" y="-4.1" text-anchor="middle" font-size="10.6" fill="#691310">Br</text><text x="18.6" y="-18.9" text-anchor="middle" font-size="10.6" fill="#C30503">−</text><text x="137.3" y="-9.6" text-anchor="middle" font-size="10.6" fill="#C30503">O</text><text x="187.6" y="4.6" text-anchor="middle" font-size="10.6" fill="#691310">Br</text><text x="195.8" y="-3.6" text-anchor="middle" font-size="10.6" fill="#691310">−</text>';
  var o0 = ION.atoms[0].slice(1), c0 = ION.atoms[4].slice(1), b0 = ION.atoms[5].slice(1);
  // How much smaller the picture must be so that every ball stays inside. pts has [x, y, z, radius]; room has the free way left, right, up and down.
  function fit(pts, o, room) {
    return pts.reduce(function (s, a) {
      var p = S.place(a, o), r = o.scale * p.f * a[3], x = p.x - o.cx, y = p.y - o.cy;
      return Math.min(s, room[0] / Math.max(r - x, 1), room[1] / Math.max(r + x, 1), room[2] / Math.max(r - y, 1), room[3] / Math.max(r + y, 1));
    }, 1);
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = S.view(c0, v.turn, v.tilt), b = S.view(b0, v.turn, v.tilt), d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]];
      var g = Math.acos(Math.abs(d[2]) / Math.hypot(d[0], d[1], d[2])) * 180 / Math.PI;
      return { angle: g, say: g < 12 ? "along" : g < 50 ? "between" : "side" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 84, cy: 106, scale: 30 }, pieces;
      o.scale *= fit(ION.atoms.map(function (a) { return a.slice(1).concat(a[0] === "H" ? 0.25 : 0.36); }), o, [82, 134, 104, 82]);
      pieces = S.molecule(ION, o, t.f2);
      var a = S.place(o0, o), c = S.place(c0, o), p = function (s) { return [a.x + s * (c.x - a.x), a.y + s * (c.y - a.y)]; };
      var q = p(0.14), r = p(0.86);
      pieces.push({ z: (a.z + c.z) / 2, svg: '<line class="path" style="stroke-dasharray:4 3" x1="' + t.f2(q[0]) + '" y1="' + t.f2(q[1]) + '" x2="' + t.f2(r[0]) + '" y2="' + t.f2(r[1]) + '"/>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<g transform="translate(216,95)">' + STEP + "</g>";
    },
  };
})());
