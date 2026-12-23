/* O1, chapter 7: one valley with two passes, and a hundred molecules that divide. See figure.yaml. */
chbFigure("two-hills-slider", (function () {
  var W = 420, H = 262, HILL = "#0F6868", LEFT = "#1D4ED8", RIGHT = "#B45309", R = 0.00831446261815324, FOOT = 170;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function curve(q) {
    var out = [], i, j, u;
    for (i = 0; i + 1 < q.length; i++) {
      for (j = 0; j <= 24; j++) {
        u = j / 24;
        out.push([q[i][0] + u * (q[i + 1][0] - q[i][0]), q[i][1] + (q[i + 1][1] - q[i][1]) * (1 - Math.cos(Math.PI * u)) / 2]);
      }
    }
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = Math.exp(v.d / (R * (v.c + 273.15))), big = Math.max(r, 1 / r);
      return { ratio: r, share: 100 * r / (1 + r), say: big < 1.02 ? "same" : big < 5 ? "both" : big < 99 ? "main" : "only" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, a = 128;
      var low = 58 - 1.2 * Math.max(0, -v.d), high = 58 - 1.2 * Math.max(0, v.d), line = [[6, 154], [38, 154], [116, low], [210, a], [304, high], [382, 160], [414, 160]];
      function pts(q) { return q.map(function (r) { return t.f2(r[0]) + "," + t.f2(r[1]); }).join(" "); }
      function text(c, x, y, s) { return '<text class="' + c + '" text-anchor="middle" x="' + x + '" y="' + t.f2(y) + '">' + s + "</text>"; }
      function stream(q, share, hex) {
        var w = 0.14 * share, way = curve(q), up = way.map(function (r) { return [r[0], r[1] - 3 - w]; }), down = way.map(function (r) { return [r[0], r[1] - 3]; });
        return '<polygon points="' + pts(up.concat(down.reverse())) + '" style="stroke:none;fill-opacity:0.7;' + ink("fill", hex) + '"/>';
      }
      var hill = curve(line);
      out.push('<polygon points="6,' + FOOT + " " + pts(hill) + " 414," + FOOT + '" style="stroke:none;fill-opacity:0.13;' + ink("fill", HILL) + '"/>');
      out.push('<polyline points="' + pts(hill) + '" style="fill:none;stroke-width:2.4;' + ink("stroke", HILL) + '"/>');
      out.push(stream([[206, a], [116, low], [38, 154]], m.share, LEFT) + stream([[214, a], [304, high], [382, 160]], 100 - m.share, RIGHT));
      out.push(text("lab", 210, a + 18, "A") + text("lab", 22, 149, "B") + text("lab", 398, 155, "C"));
      var many = Math.round(m.share);
      for (i = 0; i < 100; i++) {
        out.push('<circle r="4.4" cx="' + (14 + 8 * 2 * (i % 25)) + '" cy="' + (190 + 13 * Math.floor(i / 25)) + '" style="stroke:none;' + ink("fill", i < many ? LEFT : RIGHT) + '"/>');
      }
      out.push('<text class="lab" x="8" y="254" style="' + ink("fill", LEFT) + '">' + t.num(many, 0) + " B</text>");
      out.push('<text class="lab" x="412" y="254" text-anchor="end" style="' + ink("fill", RIGHT) + '">' + t.num(100 - many, 0) + " C</text>");
      return out.join("");
    }
  };
})());
