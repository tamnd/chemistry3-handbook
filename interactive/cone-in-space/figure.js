/* I3, chapter 6: three phosphines in the cones of Tolman. The metal is at zero, phosphorus 2.28 angstroms above it. Triphenylphosphine and tri-tert-butylphosphine
   are from crystals (entries 2010658 and 2000979 of the Crystallography Open Database), trimethylphosphine is ideal. See figure.yaml. */
chbFigure("cone-in-space", (function () {
  var S = chbSpace, W = 460, H = 380, LONG = 4.6, DOWN = 2.3, HUE = "#7C3AED";
  var CONES = [118, 145, 182], NAMES = ["PMe\u2083", "PPh\u2083", 'P<tspan dy="-5" font-size="11">t</tspan><tspan dy="5">Bu\u2083</tspan>'];
  var MOLECULES = [
    { atoms: [
      ["P",0,2.28,0], ["C",0.42,3.16,1.56], ["H",0.63,2.43,2.34], ["H",1.3,3.79,1.4], ["H",-0.42,3.79,1.86], ["C",1.14,3.16,-1.14],
      ["H",1.72,2.43,-1.72], ["H",0.56,3.79,-1.82], ["H",1.82,3.79,-0.56], ["C",-1.56,3.16,-0.42], ["H",-2.34,2.43,-0.63], ["H",-1.86,3.79,0.42],
      ["H",-1.4,3.79,-1.3]],
      bonds: [
      [0,1,1], [1,2,1], [1,3,1], [1,4,1], [0,5,1], [5,6,1], [5,7,1], [5,8,1], [0,9,1], [9,10,1], [9,11,1], [9,12,1]] },
    { atoms: [
      ["P",0,2.28,0], ["C",-1.58,3.07,0.46], ["C",1.18,3.08,1.14], ["C",0.4,3.08,-1.61], ["C",-2.76,2.51,-0.03], ["C",-1.67,4.16,1.32],
      ["C",1.3,2.55,2.43], ["C",1.97,4.18,0.8], ["C",-0.4,4.02,-2.24], ["C",1.56,2.66,-2.25], ["H",-2.71,1.76,-0.61], ["C",-3.98,3.02,0.32],
      ["C",-2.9,4.68,1.67], ["H",-0.88,4.55,1.67], ["H",0.78,1.8,2.67], ["C",2.16,3.12,3.34], ["C",2.85,4.73,1.72], ["H",1.91,4.55,-0.07],
      ["H",-1.2,4.32,-1.82], ["C",-0.04,4.52,-3.48], ["C",1.92,3.18,-3.48], ["H",2.12,2.01,-1.84], ["H",-4.78,2.63,-0.02], ["C",-4.05,4.11,1.16],
      ["H",-2.96,5.42,2.25], ["H",2.22,2.77,4.22], ["C",2.94,4.21,2.99], ["H",3.39,5.47,1.47], ["H",-0.61,5.16,-3.92], ["C",1.11,4.12,-4.1],
      ["H",2.72,2.9,-3.9], ["H",-4.9,4.47,1.4], ["H",3.53,4.6,3.62], ["H",1.36,4.47,-4.94]],
      bonds: [
      [0,1,1], [0,2,1], [0,3,1], [1,4,1], [1,5,1], [2,6,1], [2,7,1], [3,8,1], [3,9,1], [4,10,1], [4,11,1], [5,12,1], [5,13,1], [6,14,1], [6,15,1],
      [7,16,1], [7,17,1], [8,18,1], [8,19,1], [9,20,1], [9,21,1], [11,22,1], [11,23,1], [12,23,1], [12,24,1], [15,25,1], [15,26,1], [16,26,1],
      [16,27,1], [19,28,1], [19,29,1], [20,29,1], [20,30,1], [23,31,1], [26,32,1], [29,33,1]] },
    { atoms: [
      ["P",0,2.28,0], ["C",-1.43,2.93,-1.08], ["C",-0.23,2.96,1.78], ["C",1.65,2.99,-0.68], ["C",1.93,4.45,-0.4], ["C",2.79,2.14,-0.12],
      ["C",1.69,2.75,-2.2], ["H",1.01,3.25,-2.67], ["H",2.53,2.95,-2.6], ["H",1.51,1.8,-2.4], ["H",3.63,2.34,-0.5], ["H",2.86,2.22,0.83],
      ["H",2.61,1.19,-0.3], ["H",1.23,5.01,-0.74], ["H",1.97,4.61,0.56], ["H",2.75,4.75,-0.77], ["C",-0.61,4.42,1.93], ["C",1.05,2.69,2.58],
      ["C",-1.29,2.11,2.47], ["H",-2.18,2.18,2.04], ["H",-1.11,1.14,2.45], ["H",-1.45,2.32,3.4], ["H",0.97,2.92,3.49], ["H",1.3,1.74,2.55],
      ["H",1.79,3.17,2.2], ["H",-1.46,4.58,1.47], ["H",-0.71,4.68,2.82], ["H",0.04,4.97,1.49], ["C",-1.49,2.1,-2.36], ["C",-1.37,4.43,-1.46],
      ["C",-2.74,2.66,-0.39], ["H",-2.83,1.75,-0.13], ["H",-2.81,3.18,0.46], ["H",-3.51,2.91,-0.89], ["H",-1.41,5,-0.64], ["H",-0.57,4.66,-1.89],
      ["H",-2.11,4.72,-1.99], ["H",-2.23,2.33,-2.92], ["H",-0.68,2.23,-2.87], ["H",-1.55,1.17,-2.15]],
      bonds: [
      [0,1,1], [0,2,1], [0,3,1], [1,28,1], [1,29,1], [1,30,1], [2,16,1], [2,17,1], [2,18,1], [3,4,1], [3,5,1], [3,6,1], [28,37,1], [28,38,1],
      [28,39,1], [29,34,1], [29,35,1], [29,36,1], [30,31,1], [30,32,1], [30,33,1], [16,25,1], [16,26,1], [16,27,1], [17,22,1], [17,23,1], [17,24,1],
      [18,19,1], [18,20,1], [18,21,1], [4,13,1], [4,14,1], [4,15,1], [5,10,1], [5,11,1], [5,12,1], [6,7,1], [6,8,1], [6,9,1]] }];

  function outer(m) {                                            // the farthest edge of a hydrogen atom of 100 pm, seen from the metal
    return Math.max.apply(null, m.atoms.filter(function (a) { return a[0] === "H"; }).map(function (a) {
      var d = Math.hypot(a[1], a[2], a[3]);
      return (Math.acos(a[2] / d) + Math.asin(1 / d)) * 180 / Math.PI;
    }));
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var angle = CONES[v.which - 1];
      return { cone: angle, share: 50 * (1 - Math.cos(angle * Math.PI / 360)), outer: outer(MOLECULES[v.which - 1]), say: ["small", "middle", "large"][v.which - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 29.5 }, from = MOLECULES[v.which - 1], half = m.cone * Math.PI / 360, rim = [], k;
      var at = function (p) { return S.place([p[0], p[1] - DOWN, p[2]], o); }, tip = at([0, 0, 0]);
      for (k = 0; k < 72; k += 1) {
        rim.push(at([LONG * Math.sin(half) * Math.cos(k * Math.PI / 36), LONG * Math.cos(half), LONG * Math.sin(half) * Math.sin(k * Math.PI / 36)]));
      }
      var spot = function (p) { return t.f2(p.x) + "," + t.f2(p.y); }, middle = rim.reduce(function (s, p) { return s + p.z; }, 0) / 72;
      var walls = rim.map(function (p, i) { return '<polygon points="' + [tip, p, rim[(i + 1) % 72]].map(spot).join(" ") + '" fill="' + HUE + '" fill-opacity="0.07"/>'; });
      var near = rim.map(function (p, i) {
        var q = rim[(i + 1) % 72], front = (p.z + q.z) / 2 >= middle;
        return '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + HUE + '" stroke-width="' + (front ? 2.2 : 1.1) + '"/>';
      });
      var out = S.molecule({ atoms: from.atoms.map(function (a) { return [a[0], a[1], a[2] - DOWN, a[3]]; }), bonds: from.bonds }, o, t.f2);
      var ends = [0.5 / 2.28, 1 - 0.36 / 2.28].map(function (s) { return at([0, 2.28 * s, 0]); }), r = 0.5 * o.scale * tip.f, p = at([0, 2.28, 0]);
      out.push({ z: (tip.z + p.z) / 2, svg: '<line class="stick" x1="' + t.f2(ends[0].x) + '" y1="' + t.f2(ends[0].y) + '" x2="' + t.f2(ends[1].x) + '" y2="' + t.f2(ends[1].y) + '"/>' });
      out.push({ z: tip.z, svg: '<circle class="atom" cx="' + t.f2(tip.x) + '" cy="' + t.f2(tip.y) + '" r="' + t.f2(r) + '" fill="#CBD2DA"/><text class="symbol" x="' + t.f2(tip.x) +
        '" y="' + t.f2(tip.y + 0.36 * r) + '" font-size="' + t.f2(r) + '" fill="#1F2328" text-anchor="middle">M</text>' });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + walls.join("") + S.paint(out) + near.join("") +
        '<text class="lab" x="12" y="22">' + NAMES[v.which - 1] + "</text>";
    },
  };
})());
