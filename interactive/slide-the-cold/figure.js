/* E3, chapter 2: a seed and a walk, and the temperature in between where bread goes stale fastest; see figure.yaml. */
chbFigure("slide-the-cold", (function () {
  var W = 460, H = 268, X0 = 34, X1 = 446, Y0 = 226, Y1 = 34, TOP = 0.35602572, BLUE = "#0369A1", RED = "#B91C1C", OCHRE = "#B45309";
  function seed(x) { return x <= -5 ? 1 : x >= 60 ? 0 : Math.exp(-193 * (1 / (60 - x) - 1 / 65)); }
  function walk(x) { return x <= -5 ? 0 : Math.exp(-5 / (x + 5)); }
  function both(x) { return seed(x) * walk(x) / TOP; }
  function u(x) { return X0 + (x + 20) / 85 * (X1 - X0); }
  function w(y) { return Y0 - y * (Y0 - Y1); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function curve(f, hex, wide, dash) {
    var d = "", k, x;
    for (k = 0; k <= 170; k++) { x = -20 + k / 2; d += (k ? "L" : "M") + u(x).toFixed(1) + " " + w(f(x)).toFixed(1); }
    return '<path d="' + d + '" fill="none" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.temp;
      return { seed: seed(x), walk: walk(x), rate: both(x), say: x <= -5 ? "frozen" : x <= 12 ? "worst" : x < 40 ? "between" : "warm" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = u(v.temp);
      out += '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 8) + '"/>';
      for (k = -20; k <= 60; k += 10) out += '<line class="axis" x1="' + u(k).toFixed(1) + '" y1="' + Y0 + '" x2="' + u(k).toFixed(1) + '" y2="' + (Y0 + 5) + '"/>' + text(u(k), Y0 + 19, t.num(k, 0));
      out += text(X0 - 6, w(1) + 4, "1", "end") + text(X0 - 6, Y0 + 4, "0", "end") + text((X0 + X1) / 2, 262, vi ? "nhiệt độ, °C" : "temperature, °C");
      out += curve(seed, BLUE, 1.6, "5 4") + curve(walk, RED, 1.6, "5 4") + curve(both, OCHRE, 3, "");
      out += text(u(-12.5), w(1) - 8, vi ? "mầm" : "seed") + text(u(56), w(0.92) - 10, vi ? "chuyển động" : "walk") + text(u(27), w(0.32), vi ? "cả hai cùng nhau" : "both together", "start");
      out += '<line x1="' + x.toFixed(1) + '" y1="' + Y0 + '" x2="' + x.toFixed(1) + '" y2="' + (Y1 - 6) + '" stroke-width="1.2" ' + ink("stroke", "#6B7280") + "/>";
      [[m.seed, BLUE, 4], [m.walk, RED, 4], [m.rate, OCHRE, 6]].forEach(function (d) { out += '<circle cx="' + x.toFixed(1) + '" cy="' + w(d[0]).toFixed(1) + '" r="' + d[2] + '" ' + ink("fill", d[1]) + "/>"; });
      return out;
    },
  };
})());
