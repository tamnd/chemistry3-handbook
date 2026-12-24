/* F7, chapter 5: a line through the middle of ammonia, and the lines to which the six moves carry it; see figure.yaml. In space x goes right, y up and z toward the reader. */
chbFigure("does-it-fall-apart", (function () {
  var S = chbSpace, W = 400, H = 290;

  function above(deg, o) {                                      // ammonia with its axis toward the eye, turned by deg
    var H3 = [0, 120, 240].map(function (a) { a = (a + deg) * Math.PI / 180; return ["H", 0.9377 * Math.cos(a), -0.3816, -0.9377 * Math.sin(a)]; });
    return S.molecule({ atoms: [["N", 0, 0, 0]].concat(H3), bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1]] }, o, function (x) { return (Math.round(x * 100) / 100).toString(); });
  }
  function lines(deg) {                                         // the directions, from 0 to 180 degrees, of the pictures of the line
    var out = [];
    [deg, deg + 120, deg + 240, -deg, 240 - deg, 480 - deg].forEach(function (a) {
      a = ((a % 180) + 180) % 180;
      if (out.indexOf(a) < 0) out.push(a);
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { lines: lines(v.at).length, say: v.at % 60 === 0 ? "through" : v.at % 30 === 0 ? "between" : "six" }; },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 90, cx: 200, cy: 145, scale: 80 }, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      lines(v.at).reverse().forEach(function (a, i, all) {
        var c = 132 * Math.cos(a * Math.PI / 180), s = 132 * Math.sin(a * Math.PI / 180), own = i === all.length - 1;
        out.push('<line x1="' + t.f2(200 - c) + '" y1="' + t.f2(145 + s) + '" x2="' + t.f2(200 + c) + '" y2="' + t.f2(145 - s) + '" ' + (own ? 'stroke="#1D4ED8" stroke-width="3.4"/>' : 'stroke="#6B7280" stroke-width="1.5" stroke-dasharray="6 5"/>'));
      });
      return out.join("") + S.paint(above(0, o));
    },
  };
})());
