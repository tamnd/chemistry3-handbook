/* F3, chapter 13: three constants tied together and pulled by two measurements; see figure.yaml. */
chbFigure("net-of-measurements", (function () {
  var W = 420, H = 270, SAYS = -13, U = 7, READ = "#4C7391", MINE = "#B3471B", OTHER = "#8A5A00", ROWS = [62, 142, 222];
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }
  function x(v) { return 225 + 4 * v; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = 1 / (v.u * v.u), q = 1 / (U * U), na = (p * v.balls - q * SAYS) / (p + q);
      return { na: na, h: -na, e: -na / 2, say: v.u < U ? "balls" : v.u > U ? "balances" : "even" };
    },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', names = ["N", "h", "e"], k, i, at = [x(m.na), x(m.h), x(m.e)];
      for (k = 0; k < 3; k++) {
        out += '<line class="ref" x1="' + x(-44) + '" y1="' + ROWS[k] + '" x2="' + x(44) + '" y2="' + ROWS[k] + '"/>';
        for (i = -40; i <= 40; i += 20) {
          out += '<line class="ref" x1="' + x(i) + '" y1="' + (ROWS[k] - 4) + '" x2="' + x(i) + '" y2="' + (ROWS[k] + 4) + '"/>';
          if (k === 2) out += '<text class="lab" x="' + x(i) + '" y="' + (ROWS[k] + 24) + '" text-anchor="middle">' + (i > 0 ? "+" : "") + t.num(i, 0) + "</text>";
        }
        out += '<text class="lab" x="22" y="' + (ROWS[k] + 5) + '" style="font-style:italic">' + names[k] + (k ? "" : '<tspan dy="4" font-size="70%" style="font-style:normal">A</tspan>') + "</text>";
      }
      [[v.balls, v.u, 0, READ], [SAYS, U, 1, OTHER]].forEach(function (b) {
        var left = Math.max(x(b[0] - b[1]), 40), right = Math.min(x(b[0] + b[1]), W - 4);
        out += '<rect x="' + t.f2(left) + '" y="' + (ROWS[b[2]] - 9) + '" width="' + t.f2(right - left) + '" height="18" style="fill-opacity:.4;fill:' + mix(b[3], 85) + ";stroke:" + mix(b[3], 85) + '"/>';
        out += '<circle cx="' + t.f2(x(b[0])) + '" cy="' + ROWS[b[2]] + '" r="4" style="fill:' + mix(b[3], 85) + '"/>';
      });
      out += '<path d="M' + t.f2(at[0]) + " " + ROWS[0] + "L" + t.f2(at[1]) + " " + ROWS[1] + "L" + t.f2(at[2]) + " " + ROWS[2] + '" style="fill:none;stroke-width:2.5;stroke:' + mix(MINE, 90) + '"/>';
      for (k = 0; k < 3; k++) out += '<circle class="bg" cx="' + t.f2(at[k]) + '" cy="' + ROWS[k] + '" r="7" style="stroke-width:3;stroke:' + mix(MINE, 90) + '"/>';
      return out;
    },
  };
})());
