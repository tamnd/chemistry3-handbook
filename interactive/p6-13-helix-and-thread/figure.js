/* P6, chapter 13: ten links, loose and wound; see figure.yaml. Lengths in angstroms, y goes up and z comes to the reader. */
chbFigure("p6-13-helix-and-thread", (function () {
  var S = chbSpace, W = 460, H = 320, K = 10.5, i;
  var LOOSE = [[-7.2, -4.6, 0], [-5.3, -1.6, 1.4], [-6, 1.5, -0.7], [-3.3, 3.9, 0.4], [-0.7, 2.3, 2.7], [0.2, -0.9, 0.8], [2.6, -3, -1.2], [5.6, -1.4, 0.5],
    [5.4, 2.2, 1.7], [7.7, 4.4, -0.4]], WOUND = [];
  for (i = 0; i < 10; i++) WOUND.push([2.3 * Math.sin(i * Math.PI / 1.8), 1.5 * (i - 4.5), 2.3 * Math.cos(i * Math.PI / 1.8)]);
  function far(p) { var a = p[0], b = p[9]; return Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]); }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { loose: far(LOOSE), wound: far(WOUND), say: Math.abs(v.tilt) >= 70 ? "along" : "side" }; },
    draw: function (v, m, t) {
      var svg = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [[LOOSE, 118, "#FFFFFF"], [WOUND, 342, "#2B5C9E"]].forEach(function (one) {
        var o = { turn: v.turn, tilt: v.tilt, cx: one[1], cy: H / 2, scale: K }, pieces = [];
        var at = one[0].map(function (p) { return S.place(p, o, true); });
        function line(a, b, look) {
          pieces.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" ' + look + "/>" });
        }
        at.forEach(function (p, k) {
          pieces.push({ z: p.z + 0.01, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="9" fill="' + one[2] + '" stroke="#1C1F26" stroke-width="1.5"/>' });
          if (k < 9) line(p, at[k + 1], 'stroke="#1C1F26" stroke-width="4"');
          if (one[0] === WOUND && k < 6) line(p, at[k + 4], 'stroke="#BE123C" stroke-width="2" stroke-dasharray="5 4"');
        });
        svg += S.paint(pieces);
      });
      return svg;
    }
  };
})());
