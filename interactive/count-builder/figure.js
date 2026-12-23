/* A2, chapter 6: groups on the corners of a ring. The twelve turns and mirrors of the hexagon that leave the groups unchanged join their corners. */
chbFigure("count-builder", (function () {
  var W = 420, H = 270, CX = 210, CY = 132, R = 66, RAD = Math.PI / 180;
  var KINDS = ["#4D7C0F", "#C2410C", "#7C3AED", "#0369A1", "#A16207", "#BE185D"], PALE = ["#DBE5CF", "#F3D9CE", "#E5D8FB", "#CDE1EC", "#ECE0CD", "#F2D1DF"];

  function groups(v) { return [v.c1, v.c2, v.c3, v.c4, v.c5, v.c6]; }
  function count(g) {                             // the letter of each corner and the number of moves that change nothing
    var kind = [0, 1, 2, 3, 4, 5], good = 0, s, t, k, map;
    for (s = -1; s < 2; s += 2) {
      for (t = 0; t < 6; t++) {
        map = g.map(function (x, i) { return (s * i + t + 6) % 6; });
        if (map.some(function (to, i) { return g[to] !== g[i]; })) continue;
        good++;
        for (k = 0; k < 6; k++) kind[k] = Math.min(kind[k], map[k]);
      }
    }
    var first = kind.filter(function (x, i) { return kind.indexOf(x) === i; }).sort();
    return { kind: kind.map(function (x) { return first.indexOf(x); }), kinds: first.length, moves: good };
  }
  function corner(k, r) { return [CX + r * Math.sin(60 * k * RAD), CY - r * Math.cos(60 * k * RAD)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = count(groups(v));
      return { kinds: c.kinds, moves: c.moves, say: c.kinds === 1 ? "one" : c.kinds === 6 ? "six" : "some" };
    },
    draw: function (v, m, t) {
      var g = groups(v), c = count(g), f2 = t.f2, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, q;
      function line(a, b, w) { out.push('<path fill="none" stroke="#1F2328" stroke-width="' + w + '" d="M' + f2(a[0]) + " " + f2(a[1]) + "L" + f2(b[0]) + " " + f2(b[1]) + '"/>'); }
      for (k = 0; k < 6; k++) {
        line(corner(k, R), corner(k + 1, R), 1.8);
        if (k % 2 === 0) {
          p = corner(k, R - 10); q = corner(k + 1, R - 10);
          line([p[0] + 0.12 * (q[0] - p[0]), p[1] + 0.12 * (q[1] - p[1])], [q[0] - 0.12 * (q[0] - p[0]), q[1] - 0.12 * (q[1] - p[1])], 1.8);
        }
        if (g[k]) {
          line(corner(k, R), corner(k, R + 28), 1.8);
          p = corner(k, R + 40);
          out.push('<text class="lab" style="font-size:18px" x="' + f2(p[0]) + '" y="' + f2(p[1] + 6) + '" text-anchor="middle">' + (g[k] === 1 ? "R" : "S") + "</text>");
        }
      }
      for (k = 0; k < 6; k++) {
        p = corner(k, R);
        out.push('<circle fill="' + PALE[c.kind[k]] + '" stroke="' + KINDS[c.kind[k]] + '" stroke-width="1.6" cx="' + f2(p[0]) + '" cy="' + f2(p[1]) + '" r="12"/><text x="' + f2(p[0]) + '" y="' + f2(p[1] + 4.6) +
          '" font-size="14" fill="' + KINDS[c.kind[k]] + '" text-anchor="middle">' + "abcdef".charAt(c.kind[k]) + "</text>");
        p = corner(k, R - 30);
        out.push('<text class="num" x="' + f2(p[0]) + '" y="' + f2(p[1] + 4) + '" text-anchor="middle">' + (k + 1) + "</text>");
      }
      return out.join("");
    },
  };
})());
