/* I1, chapter 6: a beryllium ion with four water molecules and a magnesium ion with six, to one scale, and a fifth one that the
   reader tries to put beside beryllium; the numbers are in figure.yaml. The still twin is the figure i1-06-four-around-beryllium. */
chbFigure("four-around-beryllium", (function () {
  var S = chbSpace, W = 440, H = 270, s = 1 / Math.sqrt(3), BE = 1.67, MG = 2.09;
  var FOUR = [[s, s, s], [-s, -s, s], [-s, s, -s], [s, -s, -s]], FIFTH = [-s, -s, -s], SIX = [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1], [0, 0, -1]];
  function nearest(list, d) {
    var best = 1e9;
    list.forEach(function (p, i) { list.forEach(function (q, j) { if (j > i) best = Math.min(best, d * Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2])); }); });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { beryllium: 100 * nearest(v.fifth ? FOUR.concat([FIFTH]) : FOUR, BE), magnesium: 100 * nearest(SIX, MG), say: v.fifth ? "five" : "four" };
    },
    draw: function (v, m, t) {
      var parts = [], out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function crowd(cx, dirs, d, r, fill, name) {
        var o = { turn: v.turn, tilt: v.tilt, cx: cx, cy: 128, scale: 27 };
        function ball(p, rad, colour, edge, word) {
          var a = S.place(p, o), k = o.scale * a.f * rad;
          parts.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2(k) + '" fill="' + colour + '" stroke="' + edge + '" stroke-width="1.6"/>' +
            (word ? '<text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) + '" font-size="12" text-anchor="middle" fill="#1F2328">' + word + "</text>" : "") });
        }
        ball([0, 0, 0], r, fill, "#1F2328", name);
        dirs.forEach(function (u) {
          var bad = u === FIFTH, w = Math.abs(u[1]) > 0.9 ? [1, 0, 0] : [0, 1, 0], c = [u[1] * w[2] - u[2] * w[1], u[2] * w[0] - u[0] * w[2], u[0] * w[1] - u[1] * w[0]], n = Math.hypot(c[0], c[1], c[2]);
          ball(u.map(function (k) { return k * d; }), 0.95, bad ? "#BE123C" : "#EBA9A2", bad ? "#BE123C" : "#1F2328", "");
          [-1, 1].forEach(function (k) { ball(u.map(function (q, i) { return q * (d + 0.58) + k * 0.76 * c[i] / n; }), 0.5, "#FFFFFF", bad ? "#BE123C" : "#1F2328", ""); });
        });
      }
      crowd(115, v.fifth ? FOUR.concat([FIFTH]) : FOUR, BE, 0.42, "#D98C2B", "Be");
      crowd(320, SIX, MG, 0.74, "#7FB77E", "Mg");
      out += S.paint(parts);
      out += '<text class="lab" x="115" y="258" text-anchor="middle">' + (v.fifth ? "4 + 1" : "4") + " H₂O, 167 pm</text>";
      return out + '<text class="lab" x="320" y="258" text-anchor="middle">6 H₂O, 209 pm</text>';
    },
  };
})());
