/* P8, chapter 8: two straight lines through the measured tension of soap water; see figure.yaml. */
chbFigure("mcl-kink-of-sds", (function () {
  var W = 460, H = 300, X0 = 40, X1 = 446, Y0 = 256, Y1 = 40, LEFT = "#BE123C", RIGHT = "#15803D", DOT = "#1864AB";
  /* The soap in mmol/L and the surface tension in mN/m (data/E1/sds-cmc). */
  var SEEN = [[4.91, 48.8], [4.91, 48.7], [5.74, 46.2], [6.37, 44.4], [7.05, 42.9], [7.22, 42.3], [7.42, 41.7], [7.5, 41.5], [7.77, 40.8], [8.08, 40.3], [8.4, 40], [8.63, 40], [9.01, 39.8], [9.85, 39.6], [11.6, 39.3], [12.2, 39.2], [13.3, 39.1], [14.1, 39], [14.8, 39], [16, 39], [18.1, 38.9], [21.8, 38.6], [22.3, 38.6], [22.9, 38.7], [27.3, 38.4], [30.4, 38.2], [36.4, 38], [41, 37.8], [48.1, 37.5], [75.8, 36.8]];
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, look) { return '<line class="axis" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" style="' + (look || "") + '"/>'; }
  function lg(x) { return Math.log(x) / Math.LN10; }
  function X(c) { return X0 + (X1 - X0) * lg(c / 4) / lg(80 / 4); }
  function Y(p) { return Y0 - (Y0 - Y1) * (p - 34) / 18; }
  /* The slope and the height at 1 mmol/L of the best straight line against the logarithm. */
  function best(pts) {
    var n = pts.length, mx = 0, my = 0, a = 0, b = 0;
    pts.forEach(function (p) { mx += lg(p[0]) / n; my += p[1] / n; });
    pts.forEach(function (p) { a += (lg(p[0]) - mx) * (p[1] - my); b += (lg(p[0]) - mx) * (lg(p[0]) - mx); });
    return [a / b, my - a / b * mx];
  }
  function lines(v) {
    var l = SEEN.filter(function (p) { return p[0] <= v.last; }), r = SEEN.filter(function (p) { return p[0] >= v.first; });
    return { l: best(l), r: best(r), nl: l.length, nr: r.length };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = lines(v), k = (q.l[1] - q.r[1]) / (q.r[0] - q.l[0]), a = v.last < 8.3, b = v.first >= 8.2;
      return { cmc: Math.pow(10, k), pull: q.l[1] + q.l[0] * k, nleft: q.nl, nright: q.nr, say: a && b ? "clean" : b ? "left" : a ? "right" : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", q = lines(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = X(m.cmc), y = Y(m.pull);
      function at(l, c) { return l[1] + l[0] * lg(c); }
      /* A line from c0 to c1, cut where it leaves the picture. */
      function draw(l, c0, c1, ink) {
        if (at(l, c0) > 52) c0 = Math.pow(10, (52 - l[1]) / l[0]);
        if (at(l, c1) < 34) c1 = Math.pow(10, (34 - l[1]) / l[0]);
        return line(X(c0), Y(at(l, c0)), X(c1), Y(at(l, c1)), "stroke:" + ink + ";stroke-width:2");
      }
      out += '<rect x="' + X0 + '" y="' + Y1 + '" width="' + (X(v.last) - X0).toFixed(1) + '" height="8" fill="' + LEFT + '" fill-opacity="0.35"/>';
      out += '<rect x="' + X(v.first).toFixed(1) + '" y="' + (Y1 + 10) + '" width="' + (X1 - X(v.first)).toFixed(1) + '" height="8" fill="' + RIGHT + '" fill-opacity="0.35"/>';
      [35, 40, 45, 50].forEach(function (p) { out += line(X0, Y(p), X1, Y(p), "stroke-opacity:0.2") + text(X0 - 6, Y(p) + 4, String(p), "end"); });
      out += line(X0, Y0, X1, Y0) + line(X0, Y1, X0, Y0);
      [4, 5, 10, 20, 50].forEach(function (c) { out += line(X(c), Y0, X(c), Y0 + 4) + text(X(c), Y0 + 17, String(c)); });
      SEEN.forEach(function (p) {
        var l = p[0] <= v.last, r = p[0] >= v.first, u = X(p[0]).toFixed(1), w = Y(p[1]).toFixed(1);
        out += '<circle cx="' + u + '" cy="' + w + '" r="4" fill="' + DOT + '" fill-opacity="' + (l || r ? 1 : 0.25) + '"/>';
        if (l) out += '<circle cx="' + u + '" cy="' + w + '" r="6" fill="none" stroke="' + LEFT + '" stroke-width="1.3"/>';
        if (r) out += '<circle cx="' + u + '" cy="' + w + '" r="' + (l ? 8 : 6) + '" fill="none" stroke="' + RIGHT + '" stroke-width="1.3"/>';
      });
      out += draw(q.l, 4, Math.max(11, m.cmc * 1.2), LEFT) + draw(q.r, Math.min(6.5, m.cmc / 1.25), 80, RIGHT);
      out += line(x, Y0, x, y, "stroke-dasharray:4 3") + '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="8" fill="none" stroke="currentColor" stroke-width="1.6"/>';
      out += text(x + 8, Y0 - 22, t.num(m.cmc, 1) + " mmol/L", "start");
      out += text(8, 20, vi ? "sức căng bề mặt, mN/m" : "surface tension, mN/m", "start") + text(X1, 20, vi ? "đo được" : "measured", "end", DOT);
      return out + text((X0 + X1) / 2, Y0 + 36, vi ? "xà phòng, mmol/L" : "soap, mmol/L");
    },
  };
})());
