/* P7, chapter 11: the step beside its layer with the walk behind it, for another concentration and another exchange current. The still twin is
   figs/P7/p7-11-turn-the-supply.py. */
chbFigure("turn-the-supply", (function () {
  var W = 400, H = 262, X0 = 40, Y0 = 212, U = 3, XR = 110, YR = 60, RS = 5, RCT = 25.7, C = 20e-6, WALK = 142.35;
  var TEAL = "#0F766E", GREY = "#6B7280";
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(p, q, hex, width, dash) {
    return '<line stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' x1="' + f1(p[0]) + '" y1="' + f1(p[1]) + '" x2="' + f1(q[0]) +
      '" y2="' + f1(q[1]) + '" ' + ink("stroke", hex) + "/>";
  }
  function curve(pts, hex, width, dash) {
    return '<polyline fill="none" stroke-width="' + width + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + ' points="' +
      pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" ") + '" ' + ink("stroke", hex) + "/>";
  }
  function dot(p, r, hex) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" ' + ink("fill", hex) + "/>"; }
  function paper(xs, ys) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
    out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + (X0 + U * XR + 8) + '" y2="' + Y0 + '"/>');
    out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y0 - U * YR - 8) + '"/>');
    xs.forEach(function (x) { out.push(text("num", X0 + U * x, Y0 + 15, x)); });
    ys.forEach(function (y) { out.push(text("num", X0 - 6, Y0 - U * y + 4, y, "end")); });
    out.push(text("lab", X0 - 6, 14, "\u2212Z\u2033, ohm cm\u00b2", "start"));
    out.push(text("lab", X0 + U * XR / 2, Y0 + 31, "Z\u2032, ohm cm\u00b2"));
    return out;
  }
  function z(nu, r, s) {
    var w = 2 * Math.PI * nu, q = s / Math.sqrt(w), a = r + q, n = a * a + q * q, g = a / n, b = w * C + q / n, m = g * g + b * b;
    return [RS + g / m, b / m];
  }
  function path(r, s) {
    var pts = [], k, p;
    for (k = 0; k <= 480; k++) {
      p = z(Math.pow(10, 6 - 9 * k / 480), r, s);
      if (p[0] > XR || p[1] > YR) break;
      pts.push([X0 + U * p[0], Y0 - U * p[1]]);
    }
    return pts;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.supply), j = Math.pow(10, v.step), r = RCT / j, s = WALK / c, top = 1 / (2 * Math.PI * r * C), way = s * s / (r * r) / (2 * Math.PI);
      return { c: c, j: j, r: r, top: top, way: way, say: v.supply === 0 && v.step === 0 ? "start" : top < 10 * way ? "one" : top > 1000 * way ? "apart" : "lean" };
    },
    draw: function (v, m, t) {
      var out = paper([0, 20, 40, 60, 80, 100], [0, 20, 40, 60]);
      out.push(curve(path(RCT, WALK), GREY, 1.2), curve(path(m.r, WALK / m.c), TEAL, 2.6));
      out.push(text("lab", X0 + U * XR, 14, t.num(m.c, m.c < 1 ? 2 : 1) + " mmol/L, " + t.num(m.j, m.j < 1 ? 2 : 1) + " mA/cm\u00b2", "end", TEAL));
      return out.join("");
    },
  };
})());
