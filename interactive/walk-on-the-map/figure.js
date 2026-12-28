/* I3, chapter 6: a walk on the map of the phosphines. Left the map with ten of them, right a cut through the sphere of a metal that carries one to four of
   the chosen one. Each takes the part of the circle that its cone takes of the sphere. See figure.yaml. */
chbFigure("walk-on-the-map", (function () {
  var W = 640, H = 330, L = 62, B = 270, WIDE = 300, HIGH = 215, HUE = "#7C3AED", RED = "#BE123C";
  var LIST = [
    ['PF\u2083', 104, 2110.8],
    ['P(OMe)\u2083', 107, 2079.5],
    ['PMe\u2083', 118, 2064.1],
    ['PEt\u2083', 132, 2061.7],
    ['PPh\u2083', 145, 2068.9],
    ['P<tspan dy="-5" font-size="10">i</tspan><tspan dy="5">Pr\u2083</tspan>', 160, 2059.2],
    ['PCy\u2083', 170, 2056.4],
    ['P<tspan dy="-5" font-size="10">t</tspan><tspan dy="5">Bu\u2083</tspan>', 182, 2056.1],
    ['P(C\u2086F\u2085)\u2083', 184, 2090.9],
    ['P(<tspan font-style="italic">o</tspan>-Tol)\u2083', 194, 2066.6]];

  function x(a) { return L + (a - 100) * WIDE / 100; }
  function y(p) { return B - (p - 2050) * HIGH / 70; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = LIST[v.which - 1], part = 50 * v.count * (1 - Math.cos(p[1] * Math.PI / 360));
      return { cone: p[1], band: p[2], part: part, say: part < 80 ? "room" : part <= 110 ? "full" : "over" };
    },
    draw: function (v, m, t) {
      var s = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, vi = t.lang === "vi";
      var text = function (px, py, words, more) { return '<text class="lab" x="' + t.f2(px) + '" y="' + t.f2(py) + '" ' + (more || "") + ">" + words + "</text>"; };
      for (k = 100; k <= 200; k += 20) s += '<line class="grid" x1="' + x(k) + '" y1="' + y(2120) + '" x2="' + x(k) + '" y2="' + B + '"/>' + text(x(k), B + 18, k + "\u00b0", 'text-anchor="middle"');
      for (k = 2050; k <= 2120; k += 10) s += '<line class="grid" x1="' + L + '" y1="' + t.f2(y(k)) + '" x2="' + (L + WIDE) + '" y2="' + t.f2(y(k)) + '"/>' + text(L - 7, y(k) + 4, k, 'text-anchor="end"');
      s += '<line class="axis" x1="' + L + '" y1="' + B + '" x2="' + (L + WIDE) + '" y2="' + B + '"/><line class="axis" x1="' + L + '" y1="' + B + '" x2="' + L + '" y2="' + y(2120) + '"/>';
      s += text(L + WIDE, B + 40, vi ? "g\u00f3c n\u00f3n" : "cone angle", 'text-anchor="end"') + text(12, 24, vi ? "tham s\u1ed1, cm\u207b\u00b9" : "parameter, cm\u207b\u00b9");
      LIST.forEach(function (p, i) {
        var on = i === v.which - 1;
        s += '<circle cx="' + t.f2(x(p[1])) + '" cy="' + t.f2(y(p[2])) + '" r="' + (on ? 9 : 5) + '" fill="' + HUE + '" fill-opacity="' + (on ? 1 : 0.4) + '"/>';
      });
      var p = LIST[v.which - 1], left = p[1] > 150;
      s += text(x(p[1]) + (left ? -14 : 14), y(p[2]) - 10, p[0], left ? 'text-anchor="end"' : "");
      var cx = 510, cy = 150, r = 88, part = m.part / v.count / 100, a = Math.PI * part, over = m.part > 110;
      s += '<circle class="axis" cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none"/>';
      for (k = 0; k < v.count; k += 1) {
        var from = -a + 2 * a * k, to = from + 2 * a, q = [from, to].map(function (u) { return t.f2(cx + r * Math.sin(u)) + " " + t.f2(cy - r * Math.cos(u)); });
        s += '<path d="M' + cx + " " + cy + "L" + q[0] + "A" + r + " " + r + " 0 " + (part > 0.5 ? 1 : 0) + " 1 " + q[1] + 'Z" fill="' + (over && k === v.count - 1 ? RED : HUE) +
          '" fill-opacity="0.3" stroke="' + (over && k === v.count - 1 ? RED : HUE) + '" stroke-width="1.6"/>';
      }
      s += '<circle class="atom" cx="' + cx + '" cy="' + cy + '" r="17" fill="#CBD2DA"/><text class="symbol" x="' + cx + '" y="' + (cy + 5) + '" font-size="15" fill="#1F2328" text-anchor="middle">M</text>';
      return s + text(cx, 24, v.count + " \u00d7 " + p[0], 'text-anchor="middle"') + text(cx, 272, Math.round(m.part) + " %", 'text-anchor="middle"');
    },
  };
})());
