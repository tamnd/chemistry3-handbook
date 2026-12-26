/* I2, chapter 3: two octahedra with four A and two B. The left one stands still, and the reader turns the right one until it fits, or until it is
   sure that it never will. See figure.yaml. */
chbFigure("turn-and-compare", (function () {
  var S = chbSpace, W = 440, H = 290, SCALE = 34, FAR = 2;                          // an arm of 2 on both models
  var PLACES = [[0, 1, 0], [0, -1, 0], [0, 0, 1], [1, 0, 0], [0, 0, -1], [-1, 0, 0]];      // above, below, front left, front right, behind right, behind left
  var B = { 1: [0, 2], 2: [2, 3], 3: [0, 1] };                                     // the places of B in the three drawings of the figure
  var COLOUR = { A: ["#D7DBE2", "#1F2328"], B: ["#F5B97A", "#1F2328"], M: ["#CBD2DA", "#1F2328"] };

  function model(k) { return PLACES.map(function (p, i) { return { word: B[k].indexOf(i) >= 0 ? "B" : "A", at: p }; }); }
  function moved(v) { return model(v.drawing).map(function (a) { return { word: a.word, at: S.view(a.at, v.turn, v.tilt) }; }); }
  // the letter of the left model under each ball of the right one, or "" between two places
  function under(v) {
    var left = model(2);
    return moved(v).map(function (a) {
      var hit = left.filter(function (b) { return Math.hypot(a.at[0] - b.at[0], a.at[1] - b.at[1], a.at[2] - b.at[2]) < 0.1; });
      return hit.length ? hit[0].word : "";
    });
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var list = moved(v), u = under(v), n = 0, places = 0;
      list.forEach(function (a, i) { if (u[i]) { places += 1; } if (a.word === "B" && u[i] === "B") { n += 1; } });
      return { places: places, fit: n, say: n === 2 ? "fits" : places === 6 ? (n ? "half" : "wrong") : "between" };
    },
    draw: function (v, m, t) {
      var u = under(v), right = moved(v);
      function one(list, cx, hit) {
        var o = { turn: -45, tilt: 22, cx: cx, cy: 138, scale: SCALE }, out = [];
        function ball(p, r, c, word, ring) {
          var q = S.place(p, o), px = r * SCALE * q.f;
          out.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(px) + '" fill="' + c[0] + '"/>' +
            (ring ? '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(px + 3) + '" fill="none" stroke="#16A34A" stroke-width="2.5"/>' : "") +
            '<text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.38 * px) + '" font-size="' + t.f2(1.05 * px) + '" fill="' + c[1] +
            '" text-anchor="middle">' + word + "</text>" });
        }
        list.forEach(function (a, i) {
          var p = a.at.map(function (x) { return FAR * x; }), e = [0.2, 0.8].map(function (s) { return S.place(p.map(function (x) { return s * x; }), o); });
          out.push({ z: S.view(p, o.turn, o.tilt)[2] / 2, svg: S.line([e[0].x, e[0].y], [e[1].x, e[1].y], "stick", t.f2) });
          ball(p, 0.4, COLOUR[a.word], a.word, hit(a, i));
        });
        ball([0, 0, 0], 0.4, COLOUR.M, "M", false);
        return S.paint(out);
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        one(model(2), 110, function (a, i) {
          return a.word === "B" && right.some(function (b, k) { return b.word === "B" && u[k] === "B" && Math.hypot(a.at[0] - b.at[0], a.at[1] - b.at[1], a.at[2] - b.at[2]) < 0.1; });
        }) + one(right, 330, function (a, i) { return a.word === "B" && u[i] === "B"; }) +
        '<line x1="220" y1="12" x2="220" y2="258" stroke="#8A94A3" stroke-width="1" stroke-dasharray="4 4"/>' +
        '<text class="lab" x="110" y="280" text-anchor="middle">2</text><text class="lab" x="330" y="280" text-anchor="middle">' + v.drawing + "</text>";
    },
  };
})());
