/* O1, chapter 1: the four brothers C4H9Br. The places are those of the records in structures/, calculated shapes, turned so that no
   atom hides another one at the start. The hydrogens are left out, as in the models of the lab. */
chbFigure("brother-chooser", (function () {
  var S = chbSpace, W = 440, H = 230, SCALE = 42, SAY = ["first", "second", "third", "fourth"], MARK = "#0F6868";
  var M = [
    { name: "1-bromobutane",
      atoms: [["C", -2.68, -0.528, 0], ["C", -1.47, 0.391, 0], ["C", -0.163, -0.401, 0], ["C", 1.039, 0.528, 0], ["Br", 2.68, -0.518, 0]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]] },
    { name: "2-bromobutane",
      atoms: [["C", -1.868, -0.243, -0.641], ["C", -0.643, -1.024, -0.177], ["C", 0.678, -0.328, -0.503], ["C", 1.868, -1.249, -0.278],
        ["Br", 0.913, 1.249, 0.641]],
      bonds: [[0, 1, 1], [1, 2, 1], [2, 3, 1], [2, 4, 1]] },
    { name: "1-bromo-2-methylpropane",
      atoms: [["C", 2.039, -1.124, 0.384], ["C", 0.816, -0.32, -0.065], ["C", 0.947, 1.124, 0.429], ["C", -0.456, -0.99, 0.454],
        ["Br", -2.039, -0.302, -0.454]],
      bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [3, 4, 1]] },
    { name: "2-bromo-2-methylpropane",
      atoms: [["C", -1.395, -0.002, -0.552], ["C", -0.081, -0.001, 0.227], ["C", 0.053, 1.259, 1.078], ["C", 0.052, -1.259, 1.081],
        ["Br", 1.395, -0.003, -1.081]],
      bonds: [[0, 1, 1], [1, 2, 1], [1, 3, 1], [1, 4, 1]] }
  ];
  function near(m, i) {
    var out = [];
    m.bonds.forEach(function (b) { if (b[0] === i) out.push(b[1]); if (b[1] === i) out.push(b[0]); });
    return out;
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function carbon(m, i) { return m.atoms[i][0] === "C"; }
  function holder(m) { return near(m, m.atoms.findIndex(function (a) { return a[0] === "Br"; }))[0]; }
  function touching(m) { return near(m, holder(m)).filter(function (i) { return carbon(m, i); }); }
  /* the number of carbons on the longest way that begins at the atom i and does not go back to the atom before */
  function reach(m, i, before) {
    return 1 + near(m, i).reduce(function (most, j) { return j === before || !carbon(m, j) ? most : Math.max(most, reach(m, j, i)); }, 0);
  }

  // Moves the picture, and makes it smaller when that is not enough, so that every ball stays inside. pts has [x, y, z, radius]; box has the left, right, upper and lower border.
  function fit(pts, o, box) {
    var q = pts.map(function (a) { var p = S.place(a, o), r = o.scale * p.f * a[3]; return [p.x - o.cx - r, p.y - o.cy - r, p.x - o.cx + r, p.y - o.cy + r]; });
    function end(k) { return (k < 2 ? Math.min : Math.max).apply(null, q.map(function (b) { return b[k]; })); }
    var s = Math.min(1, (box[1] - box[0]) / (end(2) - end(0)), (box[3] - box[2]) / (end(3) - end(1)));
    o.scale *= s;
    o.cx = Math.min(Math.max(o.cx, box[0] - s * end(0)), box[1] - s * end(2));
    o.cy = Math.min(Math.max(o.cy, box[2] - s * end(1)), box[3] - s * end(3));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = M[v.show - 1];
      return { touch: touching(m).length, say: SAY[v.show - 1],
        chain: Math.max.apply(null, m.atoms.map(function (a, i) { return carbon(m, i) ? reach(m, i, -1) : 0; })) };
    },
    draw: function (v, m, t) {
      var one = M[v.show - 1], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: 100, scale: SCALE }, pieces;
      fit(one.atoms.map(function (a, i) { return a.slice(1).concat(i === holder(one) ? 0.57 : 0.48); }), o, [2, W - 2, 2, 206]);
      pieces = S.molecule(one, o, t.f2);
      function ring(i, r, width) {
        var a = one.atoms[i], p = S.place([a[1], a[2], a[3]], o);
        pieces.push({ z: p.z + 0.01, svg: '<circle fill="none" stroke-width="' + width + '" ' + ink("stroke", MARK) + ' cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) +
          '" r="' + t.f2(r * o.scale * p.f) + '"/>' });
      }
      ring(holder(one), 0.52, 4);
      touching(one).forEach(function (i) { ring(i, 0.46, 1.5); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) +
        '<text class="lab" x="' + W / 2 + '" y="' + (H - 9) + '" text-anchor="middle">' + one.name + "</text>";
    },
  };
})());
