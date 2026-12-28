/* F7, chapter 5: ammonia from above under a turn by any angle, with the square of four numbers; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("turn-any-angle", (function () {
  var S = chbSpace, W = 440, H = 270, COLOUR = ["#9F1239", "#3F6212", "#475569"];

  function short(x) {                                           // a number for the square: 0.77, and a real minus
    var s = Math.abs(x) < 0.005 ? "0" : Math.abs(Math.abs(x) - 1) < 0.005 ? "1" : Math.abs(x).toFixed(2);
    return (x <= -0.005 ? "\u2212" : "") + s;
  }
  function numbers(cx, cy, m, heads, colours, w, h, t) {        // a matrix with its middle at cx, cy
    var out = [], n = m.length, x0 = cx - n * w / 2, y0 = cy - n * h / 2, e;
    m.forEach(function (row, i) {
      row.forEach(function (x, j) {
        out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 + (i + 0.5) * h + 5) + '" text-anchor="middle">' + short(x) + "</text>");
      });
    });
    heads.forEach(function (word, j) {
      out.push('<text class="lab" x="' + t.f2(x0 + (j + 0.5) * w) + '" y="' + t.f2(y0 - 8) + '" text-anchor="middle" style="fill:' + colours[j] + '">' + word + "</text>");
    });
    [-1, 1].forEach(function (s) {
      e = cx + s * (n * w / 2 + 2);
      out.push('<path d="M' + t.f2(e) + " " + t.f2(y0) + "Q" + t.f2(e + s * 12) + " " + t.f2(cy) + " " + t.f2(e) + " " + t.f2(y0 + n * h) + '" fill="none" stroke="#334155" stroke-width="1.5"/>');
    });
    return out.join("");
  }
  function above(deg, o) {                                      // ammonia with its axis toward the eye, turned by deg
    var H3 = [0, 120, 240].map(function (a) { a = (a + deg) * Math.PI / 180; return ["H", 0.9377 * Math.cos(a), -0.3816, -0.9377 * Math.sin(a)]; });
    return S.molecule({ atoms: [["N", 0, 0, 0]].concat(H3), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, function (x) { return (Math.round(x * 100) / 100).toString(); });
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function far(p, places) {                                     // the distance from a point to the nearest of the places
    return Math.min.apply(null, places.map(function (q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }));
  }
  function clean(x) { return Math.abs(x) < 1e-12 ? 0 : x; }
  function at(a) { a *= Math.PI / 180; return [0.9377 * Math.cos(a), -0.3816, -0.9377 * Math.sin(a)]; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var g = v.by * Math.PI / 180, old = [0, 120, 240].map(at), gap = Math.max.apply(null, [0, 120, 240].map(function (a) { return far(at(a + v.by), old); }));
      if (gap < 1e-9) gap = 0;
      return { c: clean(Math.cos(g)), s: clean(Math.sin(g)), gap: gap, say: v.by % 360 === 0 ? "start" : gap === 0 ? "move" : "wrong" };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 90, cx: 130, cy: 135, scale: 92 }, pieces = above(v.by, o);
      [0, 120, 240].forEach(function (a) { pieces.push(ring(at(a), 0.36, o, t, 'fill="none" stroke="#6B7280" stroke-width="1.6" stroke-dasharray="5 4"')); });
      pieces.push(ring(at(v.by).map(function (x) { return 1.34 * x; }), 0.07, o, t, 'fill="#BE123C"'));
      return decimals('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + numbers(345, 135, [[m.c, clean(-m.s)], [m.s, m.c]], ["x", "y"], COLOUR, 56, 44, t), t);
    },
  };
})());
