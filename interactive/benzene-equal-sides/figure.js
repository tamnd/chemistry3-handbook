/* P1, chapter 10: the ring of benzene as a mean of two drawings. The sides are to scale; the corners stay at 120 degrees. */
chbFigure("benzene-equal-sides", (function () {
  var W = 400, H = 270, SINGLE = 153.6, DOUBLE = 133.9, SCALE = 0.62;

  function ring(one, two, turn) {                       // the corners, by a walk along sides that turn by 60 degrees each
    var p = [[0, 0]], k, a, l, x = 0, y = 0, c = [0, 0];
    for (k = 0; k < 5; k++) {
      a = (k * 60 - 90) * Math.PI / 180; l = (k % 2 ? two : one) * SCALE;
      x += l * Math.cos(a); y += l * Math.sin(a); p.push([x, y]);
    }
    p.forEach(function (q) { c[0] += q[0] / 6; c[1] += q[1] / 6; });
    a = turn * Math.PI / 180;
    return p.map(function (q) {
      var u = q[0] - c[0], w = q[1] - c[1];
      return [W / 2 + u * Math.cos(a) - w * Math.sin(a), H / 2 + u * Math.sin(a) + w * Math.cos(a)];
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.share / 100, d = SINGLE - DOUBLE;
      return { one: SINGLE - d * s, two: SINGLE - d * (1 - s), say: v.share === 50 ? "equal" : v.share === 0 || v.share === 100 ? "single" : "mixed" };
    },
    draw: function (v, m, t) {
      var p = ring(m.one, m.two, v.turn), still = ring(m.one, m.two, 0), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += '<polygon class="alt" points="' + still.map(function (q) { return t.f2(q[0]) + "," + t.f2(q[1]); }).join(" ") + '"/>';
      p.forEach(function (a, k) {
        var b = p[(k + 1) % 6], l = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / l, (b[1] - a[1]) / l], first = k % 2 === 0, cls = first && v.share !== 50 ? "path" : "line";
        var n = [-u[1], u[0]], mid = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], share = (first ? v.share : 100 - v.share) / 100;
        if ((W / 2 - mid[0]) * n[0] + (H / 2 - mid[1]) * n[1] < 0) n = [-n[0], -n[1]];
        out += '<line class="' + cls + '" x1="' + t.f2(a[0]) + '" y1="' + t.f2(a[1]) + '" x2="' + t.f2(b[0]) + '" y2="' + t.f2(b[1]) + '"/>';
        // the second pair of a side, as strong as its share
        out += '<line class="' + cls + '" stroke-opacity="' + t.f2(share) + '" x1="' + t.f2(a[0] + 8 * n[0] + 9 * u[0]) + '" y1="' + t.f2(a[1] + 8 * n[1] + 9 * u[1]) +
          '" x2="' + t.f2(b[0] + 8 * n[0] - 9 * u[0]) + '" y2="' + t.f2(b[1] + 8 * n[1] - 9 * u[1]) + '"/>';
        out += '<text class="num" x="' + t.f2(mid[0] - 20 * n[0]) + '" y="' + t.f2(mid[1] - 20 * n[1] + 3) + '" text-anchor="middle">' + t.num(first ? m.one : m.two, 1) + "</text>";
      });
      return out;
    }
  };
})());
