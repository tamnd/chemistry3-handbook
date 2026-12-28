/* O3, chapter 14: the leaving group under the cage and what stands in its way, to turn; see figure.yaml. */
chbFigure("wing-in-the-way", (function () {
  var S = chbSpace, W = 440, H = 260, OUT = "#BE123C", GREY = "#6B7280", BLUE = "#4C5FA8", K = 26;
  var AT = [[0, 0, 1.13], [1.25, -0.83, 0.78], [1.25, -0.83, -0.78], [0, 0, -1.13], [-1.25, -0.83, -0.78], [-1.25, -0.83, 0.78], [0, 1.04, 0]];
  var BONDS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 6], [3, 6]];
  function far(from, h, reach) {
    var d = [0, 1, 2].map(function (k) { return h[k] - from[k]; }), n = Math.hypot(d[0], d[1], d[2]);
    return [0, 1, 2].map(function (k) { return from[k] + d[k] / n * reach; });
  }
  var X = { at: far(AT[1], [1.2, -1.84, 1.21], 2.0), from: 1, r: 1.45, ink: OUT, say: "X" };
  var LEFT = [X, { at: far(AT[5], [-1.2, -1.84, 1.21], 1.09), from: 5, r: 1.1, ink: GREY, say: "H" }];
  var RIGHT = [X, { at: far(AT[5], [-1.2, -1.84, 1.21], 1.53), from: 5, r: 1.9, ink: BLUE, say: "CH3" },
    { at: far(AT[5], [-2.16, -0.35, 1.17], 1.53), from: 5, r: 1.9, ink: BLUE, say: "CH3" }];

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = S.view([0, 0, 1], v.turn, v.tilt)[2], b = S.view([0, 1, 0], v.turn, v.tilt)[2];
      var away = Math.acos(Math.min(1, Math.abs(a))) * 180 / Math.PI;
      return { away: away, say: b > 0.93 ? "above" : b < -0.93 ? "below" : Math.abs(a) > 0.93 ? "front" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function seen(p) { return S.view(p, v.turn, v.tilt); }
      function one(balls, cx, name) {
        var all = AT.map(function (a) { return [seen(a), 0.35]; }).concat(balls.map(function (b) { return [seen(b.at), b.r]; })), pieces = [];
        var mid = [0, 1].map(function (k) {
          return (Math.min.apply(null, all.map(function (a) { return a[0][k] - a[1]; })) + Math.max.apply(null, all.map(function (a) { return a[0][k] + a[1]; }))) / 2;
        });
        function page(p) { var q = seen(p); return { x: cx + K * (q[0] - mid[0]), y: 118 - K * (q[1] - mid[1]), z: q[2] }; }
        function stick(from, to, near, end, ink) {     // from the edge of one ball to the edge of the other, in space
          var n = Math.hypot(from[0] - to[0], from[1] - to[1], from[2] - to[2]);
          var q = [near / n, 1 - end / n].map(function (s) { return page([0, 1, 2].map(function (k) { return from[k] + s * (to[k] - from[k]); })); }), a = q[0], b = q[1];
          pieces.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '"' + (ink ? ' style="stroke:' + ink + '"' : "") + "/>" });
        }
        function size(i) { return i === 5 || i === 1 ? 0.27 : 0.13; }
        var p = AT.map(page);
        BONDS.forEach(function (b) { stick(AT[b[0]], AT[b[1]], size(b[0]), size(b[1])); });
        p.forEach(function (a, i) {
          pieces.push({ z: a.z + 0.01, svg: '<circle class="atom" cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + (i === 5 || i === 1 ? 7 : 3.5) + '" fill="#43474D"/>' +
            (i === 5 || i === 1 ? '<text class="symbol" x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 3.6) + '" font-size="10" fill="#FFFFFF" text-anchor="middle">' + (i + 1) + "</text>" : "") });
        });
        balls.forEach(function (b) {
          var q = page(b.at);
          stick(AT[b.from], b.at, size(b.from), 0.35, b.ink);
          pieces.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(K * b.r) + '" style="fill:' + b.ink + ";fill-opacity:0.3;stroke:" + b.ink + ';stroke-width:1.4"/>' });
          pieces.push({ z: q.z + 0.02, svg: '<text class="lab" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 4) + '" text-anchor="middle">' + (b.say === "CH3" ? 'CH<tspan class="sub" dy="3">3</tspan>' : b.say) + "</text>" });
        });
        out.push(S.paint(pieces));
        out.push('<text class="lab" x="' + cx + '" y="252" text-anchor="middle">' + name + "</text>");
      }
      one(LEFT, 112, vi ? "một nguyên tử hydrogen trên C6" : "a hydrogen atom on C6");
      one(RIGHT, 328, vi ? "hai nhóm methyl trên C6" : "two methyl groups on C6");
      return out.join("");
    },
  };
})());
