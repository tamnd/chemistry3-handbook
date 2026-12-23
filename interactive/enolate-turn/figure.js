/* O2, chapter 6: the enolate of ethanal, which the reader turns, with its extra charge or with its highest filled cloud. The still twin is
   figs/O2/o2-06-enolate-turn.py. */
chbFigure("enolate-turn", (function () {
  var S = chbSpace, W = 420, H = 270, SCALE = 47, RED = "#BE123C", BLUE = "#1D4ED8", TEAL = "#0F6868", BROWN = "#B45309";
  // flat like a table: the alpha carbon, C and O of C=O, two H and one H, in angstroms with y up
  var ION = { atoms: [["C", -1.195, 0, 0.69], ["C", 0, 0, 0], ["O", 1.1, 0, 0.635], ["H", -1.195, 0, 1.78], ["H", -2.139, 0, 0.145], ["H", 0, 0, -1.09]],
    bonds: [[0, 1, 2], [1, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1]] };
  // for the alpha carbon, C and O: the extra charge in e, the share of the highest filled pair, and the sign of the wave above the plane
  var NUMBERS = [[-0.301, 0.543, 1], [0.086, 0.108, 1], [-0.785, 0.349, -1]];

  function disc(p, r, o, hex, back, f2) {
    var q = S.place(p, o);
    return { z: q.z + back, svg: '<circle cx="' + f2(q.x) + '" cy="' + f2(q.y) + '" r="' + f2(r * o.scale * q.f) + '" fill="' + hex + '" fill-opacity="0.32" stroke="' + hex + '" stroke-width="1.1"/>' };
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = v.show - 1, up = Math.abs(Math.sin(v.tilt * Math.PI / 180));
      return { oxygen: NUMBERS[2][k], middle: NUMBERS[1][k], alpha: NUMBERS[0][k], say: k === 0 ? "charge" : up > 0.8 ? "above" : up < 0.3 ? "edge" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 214, cy: 118, scale: SCALE }, vi = t.lang === "vi" ? 1 : 0, more = [];
      NUMBERS.forEach(function (n, k) {
        var a = ION.atoms[k];
        if (v.show === 1) {
          more.push(disc([a[1], a[2], a[3]], 0.36 + 0.75 * Math.sqrt(Math.abs(n[0])), o, n[0] < 0 ? RED : BLUE, -3, t.f2));
          return;
        }
        var r = 1.35 * Math.sqrt(n[1]);
        [1, -1].forEach(function (side) { more.push(disc([a[1], side * (r + 0.12), a[3]], r, o, side * n[2] > 0 ? TEAL : BROWN, 0, t.f2)); });
      });
      var words = v.show === 1 ? [[RED, vi ? "nhiều electron hơn" : "more electrons"], [BLUE, vi ? "ít electron hơn" : "fewer electrons"]]
        : [[TEAL, vi ? "pha này" : "one phase"], [BROWN, vi ? "pha kia" : "the other phase"]];
      var key = words.map(function (w, k) {
        var x = 96 + 150 * k;
        return '<circle cx="' + x + '" cy="256" r="6" fill="' + w[0] + '" fill-opacity="0.32" stroke="' + w[0] + '"/><text class="lab" x="' + (x + 12) + '" y="260.5" style="font-size:13px">' + w[1] + "</text>";
      }).join("");
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(more.concat(S.molecule(ION, o, t.f2))) + key;
    },
  };
})());
