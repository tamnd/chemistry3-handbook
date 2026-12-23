/* O2, chapter 5: a C=O with its three neighbours, and a partner that comes from above. Step 0 is flat, step 1 is the tetrahedral middle, step 2 is flat
   again without the old group. The directions between the steps are drawn, not calculated. The still twin is figs/O2/o2-05-intermediate-turn.py. */
chbFigure("intermediate-turn", (function () {
  var S = chbSpace, W = 420, H = 280, SCALE = 46, RAD = Math.PI / 180, TETRA = Math.acos(-1 / 3) / RAD;
  var INK = { O: "#B91C1C", R: "#4B5563", Z: "#B45309", N: "#1D4ED8", C: "#0F6868" };
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function size(a) { return Math.sqrt(dot(a, a)); }
  function from(axis, flat, angle) {
    var c = Math.cos(angle * RAD), s = Math.sin(angle * RAD);
    return axis.map(function (x, i) { return c * x + s * flat[i]; });
  }
  function places(p) {
    var up = [0, 1, 0], here = Math.min(p, 1), out = { N: up }, far;
    ["O", "R", "Z"].forEach(function (k, i) {
      var a = 120 * i * RAD;
      out[k] = from(up, [Math.cos(a), 0, Math.sin(a)], 90 + (TETRA - 90) * here);
    });
    if (p > 1) ["O", "R", "N"].forEach(function (k) {
      var z = out.Z, h = dot(out[k], z), e = out[k].map(function (x, i) { return x - h * z[i]; }), n = size(e);
      out[k] = from(z, e.map(function (x) { return x / n; }), TETRA + (90 - TETRA) * (p - 1));
    });
    far = { O: 1.3, R: 1.45, N: 1.45 + 1.15 * (1 - here), Z: 1.45 + 1.15 * Math.max(p - 1, 0) };
    Object.keys(out).forEach(function (k) { out[k] = out[k].map(function (x) { return far[k] * x; }); });
    return out;
  }
  function between(a, b) { return Math.acos(dot(a, b) / size(a) / size(b)) / RAD; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var q = places(v.step);
      return { angle: between(q.O, q.R), other: between(q.O, q.N),
        say: v.step < 0.05 ? "flat" : v.step < 0.95 ? "comes" : v.step < 1.05 ? "middle" : v.step < 1.95 ? "goes" : "again" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 + 22, scale: SCALE }, q = places(v.step), out = [];
      var pair = v.step < 0.5 || v.step > 1.5, name = { O: pair ? "O" : "O⁻", R: "R", Z: "OR", N: "OH", C: "C" };
      var mid = S.place([0, 0, 0], o), at = { C: mid };
      ["O", "R", "Z", "N"].forEach(function (k) {
        var e = at[k] = S.place(q[k], o), loose = (k === "N" && v.step < 0.95) || (k === "Z" && v.step > 1.05), i, sides = k === "O" && pair ? [-3, 3] : [0];
        var dx = e.x - mid.x, dy = e.y - mid.y, n = Math.sqrt(dx * dx + dy * dy) || 1;
        for (i = 0; i < 2; i++) sides.forEach(function (s) {              // two halves, so that each half is painted at its own depth
          var far = size(q[k]), from = 0.28 / far, room = 1 - 0.62 / far, a = from + room * i / 2, b = from + room * (i + 1) / 2, sx = -dy / n * s, sy = dx / n * s;
          out.push({ z: e.z * (a + b) / 2, svg: '<line class="stick" x1="' + t.f2(mid.x + dx * a + sx) + '" y1="' + t.f2(mid.y + dy * a + sy) + '" x2="' + t.f2(mid.x + dx * b + sx) +
            '" y2="' + t.f2(mid.y + dy * b + sy) + '" style="stroke-linecap:butt;' + (loose ? "stroke-width:1.8;stroke-dasharray:4 4;stroke:" + INK[k] : "stroke-width:3") + '"/>' });
        });
      });
      Object.keys(at).forEach(function (k) {
        var p = at[k], r = SCALE * p.f * (k === "C" ? 0.32 : 0.38), z = r * 0.95;
        out.push({ z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(r) + '" fill="' + INK[k] + '"/>' +
          '<text class="symbol" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 0.36 * z) + '" font-size="' + t.f2(z) + '" fill="#FFFFFF" text-anchor="middle">' + name[k] + "</text>" });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
