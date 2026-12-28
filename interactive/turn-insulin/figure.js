/* B3, chapter 11: the insulin of a pig, entry 4INS, in angstroms, from data/B3/scissors-and-insulin/extract/insulin.csv, moved so that (1.4, -1.2, -0.1) is the middle of the picture.
   A and B are the atoms CA of the two chains; a bridge runs from CA to sulfur to sulfur to CA. The still twin with the letters is figs/B3/b3-11-pig-ox-human.py. */
chbFigure("turn-insulin", (function () {
  var S = chbSpace, W = 460, H = 350, INK = { A: "#0F6868", B: "#1E3A8A" }, SULFUR = "#CA8A04", CHAINS = {
  A: [[5.5,7.5,-3.9], [2.4,5.6,-2.4], [4,4.7,0.9], [5,8.2,1.7], [1.9,9.8,0.3], [-0.5,7.7,2.3], [1.3,8.5,5.5], [2.3,12.2,4.9], [-0.9,13.1,3.2],
     [-4,10.8,2.5], [-4.6,8.1,-0.2], [-7.6,6.3,-1.5], [-8.2,2.5,-1.9], [-8.4,3.2,-5.6], [-4.8,4.4,-5.6], [-3.7,1.4,-3.7], [-5.2,-0.9,-6.3], [-2.4,0.2,-8.5],
     [-0,-1.9,-6.4], [-1.9,-5.2,-6.8], [-0.3,-7.8,-9]],
  B: [[-14.9,4.4,0.1], [-13.1,7.2,2.1], [-9.7,8.7,2.1], [-7.3,7.1,4.6], [-4.2,8.2,6.4], [-2,5.1,6.6], [1.4,4.7,8.1], [3.7,1.8,8.8], [2.2,-1.6,9],
     [-1.2,-0.1,8.7], [-0.5,0.5,5], [0.4,-3.1,4.5], [-2.8,-4.3,6], [-4.8,-2,3.6], [-2.8,-3.4,0.7], [-3.6,-6.9,1.9], [-7.3,-6.1,2.1], [-7.4,-4.4,-1.3],
     [-5.3,-6.9,-3.3], [-6,-10.1,-1.5], [-5,-13.1,-3.6], [-3.7,-11,-6.5], [-0.9,-10.2,-4.1], [1,-6.9,-4.1], [4.4,-5.1,-4.1], [5.3,-2.9,-1.1], [7.8,-0.4,-2.4],
     [8.8,2.4,-0], [11.3,5.2,-0.9], [14.9,4.4,0.1]] };
  var BRIDGES = [
    [[-0.5,7.7,2.3], [-1.3,5.5,0.8], [-3.3,5.9,0.9], [-4.6,8.1,-0.2]],
    [[1.3,8.5,5.5], [3.1,8,7.7], [1.5,7.5,8.6], [1.4,4.7,8.1]],
    [[-1.9,-5.2,-6.8], [-4.3,-4.7,-5.6], [-3.3,-4.9,-3.9], [-5.3,-6.9,-3.3]]];
  var PLACES = [["a8", "A8", [2.3,12.2,4.9]], ["a10", "A10", [-4,10.8,2.5]], ["b30", "B30", [14.9,4.4,0.1]]];
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var best = null;
      PLACES.forEach(function (e) {
        var z = S.place(e[2], { turn: v.turn, tilt: v.tilt, cx: 0, cy: 0, scale: 1 }, true).z;
        if (!best || z > best.front) best = { front: z, say: e[0] };
      });
      return best;
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 285, cy: 175, scale: 9.7 }, all = [];
      function way(run, hex, wide) {
        var q = run.map(function (p) { return S.place(p, o, true); });
        for (var i = 0; i + 1 < q.length; i++) {
          var d = ' d="M' + f2(q[i].x) + " " + f2(q[i].y) + "L" + f2(q[i + 1].x) + " " + f2(q[i + 1].y) + '"/>';
          all.push({ z: (q[i].z + q[i + 1].z) / 2, svg: '<path stroke="#FFFFFF" stroke-width="' + (wide + 2) + '"' + d + '<path stroke="' + hex + '" stroke-width="' + wide + '" stroke-linecap="round"' + d });
        }
      }
      way(CHAINS.A, INK.A, 5);
      way(CHAINS.B, INK.B, 5);
      BRIDGES.forEach(function (b) { way(b, SULFUR, 4); });
      PLACES.forEach(function (e) {
        var p = S.place(e[2], o, true), near = e[0] === m.say;
        all.push({ z: p.z + 2, svg: '<circle cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="13" fill="' + (near ? "#FDE68A" : "#FFFFFF") + '" stroke="#BE123C" stroke-width="' + (near ? 2.6 : 1.4) + '"/><text x="' + f2(p.x) + '" y="' + f2(p.y + 4) + '" font-size="11" fill="#1F2328" text-anchor="middle">' + e[1] + "</text>" });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      [[INK.A, vi ? "chuỗi A" : "chain A"], [INK.B, vi ? "chuỗi B" : "chain B"], [SULFUR, vi ? "cầu sulfur" : "sulfur bridge"]].forEach(function (e, k) {
        out += '<line x1="12" y1="' + (24 + 22 * k) + '" x2="34" y2="' + (24 + 22 * k) + '" stroke="' + e[0] + '" stroke-width="6"/><text class="lab" x="42" y="' + (28 + 22 * k) + '">' + e[1] + "</text>";
      });
      return out + '<line class="axis" x1="12" y1="322" x2="' + f2(12 + 10 * o.scale) + '" y2="322"/><text class="lab" x="12" y="340">1 nm</text>';
    },
  };
})());
