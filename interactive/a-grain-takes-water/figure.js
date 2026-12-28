/* E3, chapter 2: a grain of starch in water that gets warmer; see figure.yaml. */
chbFigure("a-grain-takes-water", (function () {
  var W = 460, H = 268, CX = 165, CY = 134, DRY = 36, OCHRE = "#B45309", BLUE = "#0369A1", RED = "#B91C1C";
  function q(x) { return 1 / (1 + Math.exp(-(x - 62) / 2)); }
  function mass(x) { return 1.5 + 12.5 * q(x) * Math.min(1, Math.max(0.12, 0.12 + 0.88 * (x - 55) / 40)); }
  function wide(x) { return Math.pow((1 / 1.5 + mass(x) - 1) * 1.5, 1 / 3); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function drop(x, y) { return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="3.2" fill="' + BLUE + '" fill-opacity="0.35" stroke-width="1" ' + ink("stroke", BLUE) + "/>"; }
  function squiggle(x, y, a) {
    var d = "", k, s, c = Math.cos(a), n = Math.sin(a), z;
    for (k = 0; k <= 12; k++) { s = (k - 6) * 1.6; z = 2.4 * Math.sin(k * 1.25); d += (k ? "L" : "M") + (x + s * c - z * n).toFixed(1) + " " + (y + s * n + z * c).toFixed(1); }
    return '<path d="' + d + '" fill="none" stroke-width="1.8" ' + ink("stroke", OCHRE) + "/>";
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = q(v.temp);
      return { open: 100 * a, mass: mass(v.temp), wide: wide(v.temp), say: a < 0.05 ? "raw" : a < 0.95 ? "opens" : "swells" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', r = DRY * m.wide, a = m.open / 100, k, f, d, n, h = (v.temp - 20) / 75 * 170;
      out += '<circle cx="' + CX + '" cy="' + CY + '" r="' + r.toFixed(1) + '" fill="' + OCHRE + '" fill-opacity="' + (0.38 - 0.24 * a).toFixed(2) + '" stroke-width="2" ' + ink("stroke", OCHRE) + "/>";
      for (k = 1; k < 4; k++) out += '<circle cx="' + CX + '" cy="' + CY + '" r="' + (r * k / 4).toFixed(1) + '" fill="none" stroke-width="1.4" stroke-opacity="' + (1 - a).toFixed(2) + '" ' + ink("stroke", OCHRE) + "/>";
      n = Math.round((m.mass - 1.5) / 12.5 * 26);
      for (k = 0; k < n; k++) { f = 2.39996 * k; d = 0.9 * r * Math.sqrt((k + 0.5) / 26.5); out += drop(CX + d * Math.cos(f), CY + d * Math.sin(f)); }
      for (k = 0; k < 14; k++) { f = 2 * Math.PI * k / 14 + 0.2; out += drop(CX + 146 * Math.cos(f), CY + 119 * Math.sin(f)); }
      n = Math.round(Math.max(0, a - 0.4) / 0.6 * 9);
      for (k = 0; k < n; k++) { f = 2 * Math.PI * k / 9 + 0.5; out += squiggle(CX + (r + 9) * Math.cos(f), CY + (r + 9) * Math.sin(f), 2.1 * k); }
      out += '<rect x="392" y="40" width="14" height="184" rx="7" fill="none" stroke-width="1.4" ' + ink("stroke", "#6B7280") + '/><rect x="395" y="' + (221 - h - 8).toFixed(1) + '" width="8" height="' + (h + 8).toFixed(1) + '" rx="3" ' + ink("fill", RED) + "/>";
      [20, 60, 95].forEach(function (x) { var y = 213 - (x - 20) / 75 * 170; out += '<line class="axis" x1="406" y1="' + y.toFixed(1) + '" x2="412" y2="' + y.toFixed(1) + '"/>' + text(416, y + 4, String(x), "start"); });
      return out + text(399, 26, "°C");
    },
  };
})());
