/* P7, chapter 11: the point on the half circle for one frequency. The still twin is figs/P7/p7-11-walk-the-half-circle.py. */
chbFigure("walk-the-half-circle", (function () {
  var W = 400, H = 262, X0 = 40, Y0 = 212, U = 9.6, XR = 35, YR = 18, RS = 5, RCT = 25.7, C = 20e-6;
  var TEAL = "#0F766E", GREY = "#6B7280", AMBER = "#B45309";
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
  function hertz(nu, t) { return t.num(nu, nu < 10 ? 1 : 0).replace(/^(\d+)(\d{3})$/, t.lang === "vi" ? "$1\u202f$2" : "$1,$2"); }
  function z(nu) { var x = 2 * Math.PI * nu * RCT * C; return [RS + RCT / (1 + x * x), RCT * x / (1 + x * x)]; }
  function at(p) { return [X0 + U * p[0], Y0 - U * p[1]]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nu = Math.pow(10, v.lg), p = z(nu), x = 2 * Math.PI * nu * RCT * C;
      return {
        nu: nu, level: p[0], up: p[1], size: Math.sqrt(p[0] * p[0] + p[1] * p[1]), layer: 100 * x / (1 + x),
        say: x < 0.1 ? "slow" : x > 10 ? "fast" : x > 0.8 && x < 1.25 ? "top" : "arc",
      };
    },
    draw: function (v, m, t) {
      var out = paper([0, 5, 10, 15, 20, 25, 30, 35], [0, 5, 10, 15]), pts = [], k, p = at([m.level, m.up]), quick = m.level < 9, right = quick || m.level > RS + RCT / 2;
      for (k = 0; k <= 90; k++) pts.push(at([RS + RCT / 2 * (1 + Math.cos(Math.PI * k / 90)), RCT / 2 * Math.sin(Math.PI * k / 90)]));
      out.push(curve(pts, GREY, 1.4));
      [31, 100, 1000, 3100].forEach(function (nu) { out.push(dot(at(z(nu)), 2.6, GREY)); });
      out.push(line(at([0, 0]), p, TEAL, 1.8), dot(p, 5.5, TEAL));
      out.push(line(p, [p[0], Y0], AMBER, 1, "3 3"));
      out.push(text("lab", p[0] + (right ? 9 : -9), quick ? Math.min(p[1] + 5, Y0 - 5) : p[1] - 8, hertz(m.nu, t) + " Hz", right ? "start" : "end", TEAL));
      return out.join("");
    },
  };
})());
