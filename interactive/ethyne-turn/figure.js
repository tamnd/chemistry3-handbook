/* O1, chapter 11: ethane, ethene and ethyne with their pi clouds; see figure.yaml. `chb model ethyne` prints the places. */
chbFigure("ethyne-turn", (function () {
  var S = chbSpace, W = 420, H = 250;
  var MOLECULES = [
    { atoms: [["C", 0.768, 0.0, 0.0], ["C", -0.768, 0.0, 0.0], ["H", 1.1573, -1.0192, 0.0], ["H", 1.1573, 0.5096, 0.8826],
        ["H", 1.1573, 0.5096, -0.8826], ["H", -1.1573, 1.0192, 0.0], ["H", -1.1573, -0.5096, -0.8826],
        ["H", -1.1573, -0.5096, 0.8826]],
      bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1], [1, 5, 1], [1, 6, 1], [1, 7, 1]] },
    { atoms: [["C", 0.6695, 0.0, 0.0], ["C", -0.6695, 0.0, 0.0], ["H", 1.2321, 0.0, 0.9289], ["H", 1.2321, 0.0, -0.9289],
        ["H", -1.2321, 0.0, 0.9289], ["H", -1.2321, 0.0, -0.9289]],
      bonds: [[0, 1, 2], [0, 2, 1], [0, 3, 1], [1, 4, 1], [1, 5, 1]] },
    { atoms: [["C", 0.6013, 0.0, 0.0], ["C", -0.6013, 0.0, 0.0], ["H", 1.6644, 0.0, 0.0], ["H", -1.6644, 0.0, 0.0]],
      bonds: [[0, 1, 3], [0, 2, 1], [1, 3, 1]] }];
  var CLOUDS = [[], [[[0, 1, 0], "#0F6868"]], [[[0, 1, 0], "#0F6868"], [[0, 0, 1], "#BE123C"]]];
  var LENGTH = [153, 134, 120], ENERGY = [377, 728, 965];
  // The shadow of an egg on the page is an ellipse. It comes from the three half axes, each one seen from the eye.
  function egg(mid, axes, hex, dark, o, f2) {
    var q = S.place(mid, o), a = 0, b = 0, c = 0;
    axes.forEach(function (v) { var w = S.view(v, o.turn, o.tilt); a += w[0] * w[0]; b += w[0] * w[1]; c += w[1] * w[1]; });
    var h = (a + c) / 2, d = Math.hypot((a - c) / 2, b), r = o.scale * q.f, deg = -Math.atan2(2 * b, a - c) * 90 / Math.PI;
    return { z: q.z, svg: '<ellipse cx="0" cy="0" rx="' + f2(r * Math.sqrt(h + d)) + '" ry="' + f2(r * Math.sqrt(Math.max(0, h - d))) +
      '" transform="translate(' + f2(q.x) + " " + f2(q.y) + ") rotate(" + f2(deg) + ')" fill="' + hex + '" fill-opacity="' + f2(dark) +
      '" stroke="' + hex + '" stroke-opacity="' + f2(Math.min(1, 1.6 * dark)) + '"/>' };
  }
  function sub(a, b) { return [a[0] - b[0], a[1] - b[1], a[2] - b[2]]; }
  function mul(a, k) { return [a[0] * k, a[1] * k, a[2] * k]; }
  function add(a, b) { return sub(a, mul(b, -1)); }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function unit(a) { return mul(a, 1 / Math.hypot(a[0], a[1], a[2])); }
  // One pi cloud over the bond from a to b: an egg on each side, in the direction up.
  function cloud(a, b, up, hex, dark, o, f2) {
    var w = sub(b, a), n = unit(w), half = Math.hypot(w[0], w[1], w[2]) / 2 + 0.4;
    return [1, -1].map(function (k) {
      return egg(add(mul(add(a, b), 0.5), mul(up, 0.85 * k)), [mul(n, half), mul(cross(n, up), 0.4), mul(up, 0.42)], hex, dark, o, f2);
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var i = v.pick - 1, rod = S.view([1, 0, 0], v.turn, v.tilt);      // how the line through the two atoms is seen
      var end = i === 2 && Math.abs(rod[2]) > 0.96;
      return { clouds: CLOUDS[i].length, length: LENGTH[i], energy: ENERGY[i], say: end ? "end" : ["none", "one", "two"][i] };
    },
    draw: function (v, m, t) {
      var i = v.pick - 1, M = MOLECULES[i], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 64 };
      var parts = S.molecule(M, o, t.f2);
      CLOUDS[i].forEach(function (c) {
        parts = parts.concat(cloud(M.atoms[0].slice(1), M.atoms[1].slice(1), c[0], c[1], 0.36, o, t.f2));
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts);
    },
  };
})());
