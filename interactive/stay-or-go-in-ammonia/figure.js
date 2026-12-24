/* F7, chapter 5: ammonia from above under each of its six moves, with a ring on each atom that stays; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("stay-or-go-in-ammonia", (function () {
  var S = chbSpace, W = 400, H = 280, NAME = ["E", "C\u2083", "C\u2083\u00b2", "\u03c3\u2081", "\u03c3\u2082", "\u03c3\u2083"];
  var MOVE = [[0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [2, 1, 0], [1, 0, 2]];                       // place k goes to place MOVE[n][k]

  function above(deg, o) {                                      // ammonia with its axis toward the eye, turned by deg
    var H3 = [0, 120, 240].map(function (a) { a = (a + deg) * Math.PI / 180; return ["H", 0.9377 * Math.cos(a), -0.3816, -0.9377 * Math.sin(a)]; });
    return S.molecule({ atoms: [["N", 0, 0, 0]].concat(H3), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, function (x) { return (Math.round(x * 100) / 100).toString(); });
  }
  function ring(p, r, o, t, look) {                             // a circle that marks a place in space
    var a = S.place(p, o);
    return { z: a.z - 0.05, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(r * o.scale * a.f) + '" ' + look + "/>" };
  }
  function arrow(p, q, colour, width, dash, t) {                // an arrow on the page
    var a = Math.atan2(q[1] - p[1], q[0] - p[0]), L = 7 + 1.5 * width;
    function back(d) { return t.f2(q[0] - L * Math.cos(a + d)) + " " + t.f2(q[1] - L * Math.sin(a + d)); }
    return '<line x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0] - 5 * Math.cos(a)) + '" y2="' + t.f2(q[1] - 5 * Math.sin(a)) + '" stroke="' + colour + '" stroke-width="' + width + '"' +
      (dash ? ' stroke-dasharray="5 4"' : "") + '/><path d="M' + t.f2(q[0]) + " " + t.f2(q[1]) + "L" + back(0.42) + "L" + back(-0.42) + 'Z" fill="' + colour + '"/>';
  }
  function at(a, r, y) { a *= Math.PI / 180; return [r * Math.cos(a), y, -r * Math.sin(a)]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var stay = 1 + MOVE[v.move - 1].filter(function (p, k) { return p === k; }).length, each = v.move === 1 ? 3 : v.move < 4 ? 0 : 1;
      return { stay: stay, each: each, sum: stay * each, say: v.move === 1 ? "all" : v.move < 4 ? "turn" : "mirror" };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 90, cx: 200, cy: 140, scale: 84 }, pieces = above(0, o), GREEN = 'fill="none" stroke="#15803D" stroke-width="3.4"', out = [], a, p, q, i, bow = [];
      pieces.push(ring([0, 0, 0], 0.47, o, t, GREEN));
      MOVE[v.move - 1].forEach(function (to, k) {
        if (to === k) pieces.push(ring(at(120 * k, 0.9377, -0.3816), 0.35, o, t, GREEN));
        p = S.place(at(120 * k, 1.56, -0.3816), o);
        out.push('<text class="lab" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 5) + '" text-anchor="middle">' + (k + 1) + "</text>");
      });
      if (v.move > 3) {
        a = 120 * (v.move - 4);
        p = S.place(at(a, 1.42, -0.3816), o);
        q = S.place(at(a + 180, 1.3, -0.3816), o);
        out.unshift('<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="#B45309" stroke-width="2.4" stroke-dasharray="8 5"/>');
      } else if (v.move > 1) {
        for (i = 0; i <= 30; i++) {
          p = S.place(at(6 + (120 * (v.move - 1) - 12) * i / 30, 0.62, -0.3816), o);
          bow.push([p.x, p.y]);
        }
        out.push('<path d="M' + bow.map(function (b) { return t.f2(b[0]) + " " + t.f2(b[1]); }).join("L") + '" fill="none" stroke="#1D4ED8" stroke-width="2.2"/>', arrow(bow[28], bow[30], "#1D4ED8", 2.2, false, t));
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + (v.move > 3 ? out.shift() : "") + S.paint(pieces) + out.join("") + '<text class="lab" x="24" y="34">' + NAME[v.move - 1] + "</text>";
    },
  };
})());
