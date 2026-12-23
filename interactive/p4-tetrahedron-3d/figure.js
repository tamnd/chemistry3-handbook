/* I1, chapter 9: the molecule P4 to turn, in angstroms. See figure.yaml. */
chbFigure("p4-tetrahedron-3d", (function () {
  var S = chbSpace, W = 440, H = 336, EDGE = 2.199, RAD = Math.PI / 180, MARK = "#0F6868";
  var high = EDGE * Math.sqrt(2 / 3), wide = EDGE / Math.sqrt(3);
  var at = [90, 210, 330].map(function (a) { return [wide * Math.cos(a * RAD), -high / 4, wide * Math.sin(a * RAD)]; }).concat([[0, 0.75 * high, 0]]);
  var bonds = [[0, 1, 1], [0, 2, 1], [1, 2, 1], [0, 3, 1], [1, 3, 1], [2, 3, 1]], FACE = [1, 0, 3];       // the marked corner comes first

  function less(p, q) { return [p[0] - q[0], p[1] - q[1], p[2] - q[2]]; }
  function long(p) { return Math.hypot(p[0], p[1], p[2]); }
  function between(p, q) { return Math.acos(Math.max(-1, Math.min(1, (p[0] * q[0] + p[1] * q[1] + p[2] * q[2]) / (long(p) * long(q))))) / RAD; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var q = FACE.map(function (i) { return S.view(at[i], v.turn, v.tilt); }), a = less(q[1], q[0]), b = less(q[2], q[0]);
      var up = (a[0] * b[1] - a[1] * b[0]) / (long(a) * long(b) * Math.sin(60 * RAD));                     // 1 or -1 when the face lies in the page
      return { edge: 100 * long(a), angle: between(a, b), page: between([a[0], a[1], 0], [b[0], b[1], 0]), say: v.show === 2 ? "pairs" : v.show === 0 ? "bonds" : Math.abs(up) > 0.995 ? "flat" : "face" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 62 }, f2 = t.f2, d = "", k, q, tag;
      var parts = S.molecule({ atoms: at.map(function (p) { return ["P"].concat(p); }), bonds: bonds }, o, f2);
      var c = at[FACE[0]], a = less(at[FACE[1]], c), b = less(at[FACE[2]], c), mid;
      function on(s, r) {                         // a point of the arc in the marked corner: s from 0 to 1
        var x = Math.sin((1 - s) * 60 * RAD) / Math.sin(60 * RAD), y = Math.sin(s * 60 * RAD) / Math.sin(60 * RAD);
        return S.place([0, 1, 2].map(function (n) { return c[n] + r / EDGE * (x * a[n] + y * b[n]); }), o);
      }
      for (k = 0; k <= 12; k++) { q = on(k / 12, 0.78); d += (k ? "L" : "M") + f2(q.x) + " " + f2(q.y); }
      mid = on(0.5, 0.78); tag = on(0.5, 1.12);
      q = at.map(function (p) { return S.place(p, o); });
      if (q.some(function (p, i) { return i !== FACE[0] && Math.hypot(p.x - tag.x, p.y - tag.y) < 30; })) tag = on(0.5, -0.62);   // no number on a ball: outside the corner then
      if (v.show === 1) {
        q = FACE.map(function (i) { return S.place(at[i], o); });
        parts.push({ z: Math.min(q[0].z, q[1].z, q[2].z) - 0.02, svg: '<path fill="' + MARK + '" fill-opacity="0.28" d="M' + q.map(function (p) { return f2(p.x) + " " + f2(p.y); }).join("L") + 'Z"/>' });
      }
      parts.push({ z: mid.z + 0.05, svg: '<path fill="none" stroke="' + MARK + '" stroke-width="2.4" d="' + d + '"/>' });
      if (v.show === 2) at.forEach(function (p) { parts.push(S.lobe(p, p.map(function (x) { return x / long(p); }), o, f2)); });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        (m.page > 25 && v.show < 2 ? '<text class="lab" style="font-size:13px" x="' + f2(tag.x) + '" y="' + f2(tag.y + 4) + '" text-anchor="middle">60°</text>' : "");
    },
  };
})());
