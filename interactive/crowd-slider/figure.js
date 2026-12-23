/* A1, chapter 6: a plus ion and its crowd in more and more salt; see figure.yaml. The same places as in figs/A1/a1-06-no-salt-much-salt.py. */
chbFigure("crowd-slider", (function () {
  var W = 400, H = 260, X = 200, Y = 124, K = 22, HALF = 5, DEEP = 4, PLUS = "#B45309", MINUS = "#1D4ED8";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function chance(r, thick, sign) { return Math.exp(-sign * 0.715 / r * Math.exp(-r / thick)); }
  function crowd(i) {
    var out = [], n = Math.round(0.602214 * 2 * i * 4 * HALF * HALF * DEEP), s = 20261223, thick = 0.304 / Math.sqrt(i);
    for (var k = 0; k < n; k++) {
      var u = [];
      for (var j = 0; j < 4; j++) { s = (s * 16807) % 2147483647; u.push(s / 2147483647); }
      var x = HALF * (2 * u[0] - 1), y = HALF * (2 * u[1] - 1), z = DEEP * (u[2] - 0.5), r = Math.sqrt(x * x + y * y + z * z);
      if (r < 0.35 || Math.sqrt(x * x + y * y) < 0.3) continue;
      var a = chance(r, thick, -1), b = chance(r, thick, 1);
      out.push([x, y, u[3] < a / (a + b) ? -1 : 1]);
    }
    return out;
  }
  function ion(x, y, r, s, w) {
    var hex = s < 0 ? MINUS : PLUS, a = 0.5 * r;
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + hex + '" fill-opacity="0.18" stroke-width="' + w + '" ' + ink("stroke", hex) + "/>"
      + '<path fill="none" stroke-width="' + (w + 0.3) + '" ' + ink("stroke", hex) + ' d="M' + (x - a).toFixed(1) + " " + y.toFixed(1) + "h" + (2 * a).toFixed(1)
      + (s > 0 ? "M" + x.toFixed(1) + " " + (y - a).toFixed(1) + "v" + (2 * a).toFixed(1) : "") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = 0.304 / Math.sqrt(v.salt / 1000);
      return { thick: d, ions: crowd(v.salt / 1000).length, say: d > HALF ? "wide" : d < 0.6 ? "thin" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", side = 2 * K * HALF, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], full = m.thick > HALF;
      out.push('<rect x="' + (X - side / 2) + '" y="' + (Y - side / 2) + '" width="' + side + '" height="' + side + '" fill="' + MINUS + '" fill-opacity="' + (full ? 0.07 : 0.01) + '" stroke-width="1" ' + ink("stroke", "#9CA3AF") + "/>");
      if (!full) out.push('<circle cx="' + X + '" cy="' + Y + '" r="' + (K * m.thick).toFixed(1) + '" fill="' + MINUS + '" fill-opacity="0.09" stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", MINUS) + "/>");
      crowd(v.salt / 1000).forEach(function (p) { out.push(ion(X + K * p[0], Y - K * p[1], 5.2, p[2], 0.9)); });
      out.push(ion(X, Y, 8.5, 1, 2));
      out.push('<text class="lab" x="' + X + '" y="' + (H - 8) + '" text-anchor="middle">' + (vi ? "khung rộng 10 nm" : "the window is 10 nm wide") + "</text>");
      return out.join("");
    }
  };
})());
