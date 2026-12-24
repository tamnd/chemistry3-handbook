/* B1, chapter 12: a screw of two strands and the light that it sends to a film 100 mm away, with light of 0.154 nm. The strength of a spot is a sum of
   squares of Bessel functions, for points on a cylinder of 0.92 nm. The flat bases, one at each step on the axis, give the
   strong spot in the middle of line `count`. The still picture is figs/B1/b1-12-spots-from-a-screw.py. */
chbFigure("spots-from-a-screw", (function () {
  var W = 440, H = 330, LIGHT = 0.154, FILM = 100, RADIUS = 0.92, SHIFT = 3 / 8, ONE = "#1E3A8A", TWO = "#6D8FD8", HOT = "#C2410C";
  var CX = 300, CY = 160, MM = 2.35, TOP = 58, SIDE = 46;
  function height(n, turn) { return FILM * Math.tan(Math.asin(n * LIGHT / turn)); }
  function bessel(n, x) {
    for (var k = 0, s = 0; k < 64; k++) { var a = (k + 0.5) * Math.PI / 64; s += Math.cos(n * a - x * Math.sin(a)); }
    return s / 64;
  }
  function spots(step, count) {
    var out = [], turn = step * count;
    for (var n = 1; n <= count; n++) {
      var up = Math.asin(n * LIGHT / turn), both = Math.pow(Math.cos(Math.PI * n * SHIFT), 2), light = [], k;
      if (n === count) out.push([0, FILM * Math.tan(up), 1]);
      for (k = 0; k <= 66; k++) {
        var r = 0.04 * k, s = 0;
        if (both > 0.001) for (var m = -1; m <= 2; m++) s += Math.pow(bessel(n - count * m, 2 * Math.PI * r * RADIUS), 2);
        light.push(both * s * Math.exp(-0.5 * Math.pow(r / 1.5, 2)));
      }
      for (k = 0; k < 66; k++) {
        if (light[k] < 0.02 || (n === count && !k) || (k && light[k] < light[k - 1]) || light[k] <= light[k + 1]) continue;
        var q = (1 + Math.pow(Math.cos(up), 2) - Math.pow(LIGHT * 0.04 * k, 2)) / (2 * Math.cos(up));
        if (q > 1 && k) continue;
        var a = Math.acos(Math.min(q, 1)), x = FILM * Math.tan(a), y = FILM * Math.tan(up) / Math.cos(a);
        if (x < SIDE - 3 && y < TOP - 1.5) out.push([x < 0.5 ? 0 : x, y, light[k]]);
      }
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var turn = v.step * v.count, right = Math.abs(v.step - 0.34) < 0.001;
      return { turn: turn, first: height(1, turn), strong: height(v.count, turn), line: v.count, say: right && v.count === 10 ? "dna" : !right ? "step" : v.count > 10 ? "more" : "fewer" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', nm = 44, foot = 298, high = 6.2, x0 = 84, all = [];
      function text(x, y, s, anchor, colour) { return '<text class="lab" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
      [TWO, ONE].forEach(function (ink, i) {
        for (var k = 0; k < 120; k += 2) {
          var pts = [k, k + 1, k + 2].map(function (j) {
            var z = high * j / 120, a = 2 * Math.PI * (z / m.turn - (i ? 0 : SHIFT));
            return [x0 + nm * RADIUS * Math.sin(a), foot - nm * z, Math.cos(a)];
          });
          var d = "M" + pts.map(function (q) { return f2(q[0]) + " " + f2(q[1]); }).join("L");
          all.push([pts[1][2], '<path fill="none" stroke="#FFFFFF" stroke-width="8" d="' + d + '"/><path fill="none" stroke="' + ink + '" stroke-width="6" d="' + d + '"/>']);
        }
      });
      all.sort(function (a, b) { return a[0] - b[0]; });
      out += all.map(function (a) { return a[1]; }).join("");
      for (var k = 0; k <= v.count; k++) { var y = foot - nm * v.step * k; out += '<line x1="140" y1="' + f2(y) + '" x2="150" y2="' + f2(y) + '" stroke="' + (k % v.count ? "#6B7280" : HOT) + '" stroke-width="' + (k % v.count ? 1.4 : 2.4) + '"/>'; }
      out += text(82, 320, vi ? "một vòng: " + v.count + " bậc" : "one turn: " + v.count + " steps", "middle");
      out += '<rect x="' + f2(CX - MM * SIDE) + '" y="' + f2(CY - MM * TOP) + '" width="' + f2(2 * MM * SIDE) + '" height="' + f2(2 * MM * TOP) + '" fill="#EFEFEA" stroke="#9CA3AF"/>';
      spots(v.step, v.count).forEach(function (s) {
        [1, -1].forEach(function (a) { [1, -1].forEach(function (b) {
          if (a < 0 && !s[0]) return;
          var ink = ' fill="#1F2937" fill-opacity="' + f2(0.5 * Math.min(1, 1.9 * Math.sqrt(s[2]))) + '"';
          [[4.2, 1.6], [2.3, 0.9]].forEach(function (r) { out += '<ellipse cx="' + f2(CX + MM * a * s[0]) + '" cy="' + f2(CY - MM * b * s[1]) + '" rx="' + f2(MM * r[0]) + '" ry="' + f2(MM * r[1]) + '"' + ink + "/>"; });
        }); });
      });
      out += '<circle cx="' + CX + '" cy="' + CY + '" r="6" fill="#1F2937"/>';
      [[1, m.first], [v.count, m.strong]].forEach(function (e) {
        var y = CY - MM * e[1], x = CX + MM * SIDE;
        out += '<line x1="' + f2(x - 7) + '" y1="' + f2(y) + '" x2="' + f2(x + 3) + '" y2="' + f2(y) + '" stroke="' + HOT + '" stroke-width="2.4"/>' + text(x + 7, y + 4, String(e[0]), "start", HOT);
      });
      return out + text(CX, 320, vi ? "phim cách 100 mm" : "film, 100 mm away", "middle");
    },
  };
})());
