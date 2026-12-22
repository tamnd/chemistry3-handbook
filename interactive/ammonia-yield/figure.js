/* P2, chapter 5: a map of the percent of ammonia at the end, with a point for one temperature and one pressure. */
chbFigure("ammonia-yield", (function () {
  var W = 400, H = 262, X0 = 44, X1 = 372, Y0 = 226, Y1 = 34, TOP = Math.log(300);
  var LEVELS = [0.2, 0.5, 1, 2, 5, 10, 20, 30, 40, 50, 60, 70, 80];

  function root(t) { return Math.exp(-13.57 + 6199 / (t + 273.15)); }        // the line through eight measured points
  function part(t, p) { var c = Math.sqrt(27 / 256) * p * root(t); return (2 * c + 1 - Math.sqrt(4 * c + 1)) / (2 * c); }
  function press(t, y) { return y / ((1 - y) * (1 - y)) / Math.sqrt(27 / 256) / root(t); }
  function X(t) { return X0 + (X1 - X0) * (t - 300) / 300; }
  function Y(p) { return Y0 - (Y0 - Y1) * Math.log(p) / TOP; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y = part(v.t, v.p);
      return { y: 100 * y, root: root(v.t), left: 100 * (1 - y), say: y < 0.01 ? "trace" : y < 0.3 ? "some" : y < 0.5 ? "good" : "most" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", s;
      LEVELS.forEach(function (level) {
        var pts = [], i, p;
        for (i = 300; i <= 600; i += 2) { p = press(i, level / 100); if (p >= 1 && p <= 300) pts.push([X(i), Y(p)]); }
        if (pts.length < 6) return;
        out.push('<polyline class="path" style="stroke-width:' + (0.8 + 0.012 * level).toFixed(2) + '" fill="none" points="' +
          pts.map(function (q) { return t.f2(q[0]) + "," + t.f2(q[1]); }).join(" ") + '"/>');
        var q = pts[Math.floor(pts.length / 2)], name = t.num(level, level < 1 ? 1 : 0), wide = 5 + 5.5 * name.length;
        out.push('<rect class="bg" x="' + t.f2(q[0] - wide / 2) + '" y="' + t.f2(q[1] - 6) + '" width="' + wide + '" height="12"/>', text("num", q[0], q[1] + 3.5, name));
      });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y1 + '" x2="' + X0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (s = 300; s <= 600; s += 50) {
        out.push('<line class="tick" x1="' + t.f2(X(s)) + '" y1="' + Y0 + '" x2="' + t.f2(X(s)) + '" y2="' + (Y0 + 4) + '"/>', text("num", X(s), Y0 + 16, s));
      }
      [1, 2, 5, 10, 20, 50, 100, 200].forEach(function (p) {
        out.push('<line class="tick" x1="' + (X0 - 4) + '" y1="' + t.f2(Y(p)) + '" x2="' + X0 + '" y2="' + t.f2(Y(p)) + '"/>', text("num", X0 - 7, Y(p) + 3.5, p, "end"));
      });
      out.push(text("lab", X1, Y0 + 31, vi ? "nhiệt độ, °C" : "temperature, °C", "end"), text("lab", 8, 18, vi ? "áp suất, bar" : "pressure, bar", "start"));
      out.push('<path class="ref" fill="none" d="M' + X0 + " " + t.f2(Y(v.p)) + "H" + t.f2(X(v.t)) + "V" + Y0 + '"/>');
      out.push('<circle class="fill-a" cx="' + t.f2(X(v.t)) + '" cy="' + t.f2(Y(v.p)) + '" r="6.5"/>');
      return out.join("");
    },
  };
})());
