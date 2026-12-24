/* F7, chapter 3: penta-2,3-diene or its mirror picture that turns over the places of penta-2,3-diene; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("penta-2-3-diene-pair", (function () {
  var S = chbSpace, W = 400, H = 290;
  var LIST = [
    { atoms: [["C", 2.146, 0, 1.236], ["C", 1.308, 0, 0], ["C", 0, 0, 0], ["C", -1.308, 0, 0], ["C", -2.146, 1.236, 0], ["H", 2.786, -0.887, 1.252], ["H", 2.786, 0.887, 1.252], ["H", 1.539, 0, 2.147], ["H", 1.838, 0, -0.949], ["H", -1.838, -0.949, 0], ["H", -2.786, 1.252, -0.887], ["H", -2.786, 1.252, 0.887], ["H", -1.539, 2.147, 0]],
    bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 2], [3, 4, 1], [0, 5, 1], [0, 6, 1], [0, 7, 1], [1, 8, 1], [3, 9, 1], [4, 10, 1], [4, 11, 1], [4, 12, 1]] }];
  function moved(p, v) {                                        // the picture in a mirror through the long line, then the half turn about the upright line, then the turn about the long line
    var q = v.form === 2 ? [p[0], p[1], -p[2]] : p;
    return about(v.over ? about(q, [0, 1, 0], 180) : q, [1, 0, 0], v.by);
  }

  function about(p, w, deg) {                                   // the turn of p about the direction w through the middle
    var a = deg * Math.PI / 180, c = Math.cos(a), s = Math.sin(a), n = Math.hypot(w[0], w[1], w[2]), k = [w[0] / n, w[1] / n, w[2] / n];
    var d = (k[0] * p[0] + k[1] * p[1] + k[2] * p[2]) * (1 - c), x = [k[1] * p[2] - k[2] * p[1], k[2] * p[0] - k[0] * p[2], k[0] * p[1] - k[1] * p[0]];
    return [0, 1, 2].map(function (i) { return p[i] * c + x[i] * s + k[i] * d; });
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function wrong(old, f) {                                      // how many atoms come to a place where no atom of their kind was
    return old.filter(function (a) {
      var q = f(a.slice(1));
      return !old.some(function (b) { return b[0] === a[0] && Math.hypot(q[0] - b[1], q[1] - b[2], q[2] - b[3]) < 0.03; });
    }).length;
  }
  function model(f, old, bonds, o, t) {                         // the molecule after the move f, over rings at the old places
    var now = old.map(function (a) { return [a[0]].concat(f(a.slice(1))); }), out = S.molecule({ atoms: now, bonds: bonds }, o, t.f2);
    old.forEach(function (a) { out.push(ring(a.slice(1), a[0] === "H" ? 0.33 : 0.45, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.5" stroke-dasharray="5 4"')); });
    return out;
  }
  function dot(p, o, t) {                                       // a red dot on the outside of one atom, to follow it
    var a = ring(p.map(function (x) { return x * (1 + 0.32 / Math.hypot(p[0], p[1], p[2])); }), 0.07, o, t, 'fill="#BE123C"');
    a.z += 0.5;
    return a;
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var miss = wrong(LIST[0].atoms, function (p) { return moved(p, v); });
      return { miss: miss, say: v.form === 2 ? "picture" : miss ? "wrong" : v.over ? "move" : "start" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 200, cy: 145, scale: 41 }, one = LIST[0], k = one.atoms.length - 1;
      function f(p) { return moved(p, v); }
      var pieces = model(f, one.atoms, one.bonds, o, t).concat([dot(f(one.atoms[k].slice(1)), o, t)]);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces);
    },
  };
})());
