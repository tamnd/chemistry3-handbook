/* M2, chapter 7: an open chain of n equal atoms and its levels, x = 2 cos(j pi/(n + 1)), drawn with alpha + 2 beta at the bottom.
   One electron from each atom fills the lower half. See figure.yaml. */
chbFigure("levels-become-a-band", (function () {

  var W = 460, H = 262, MID = 128, UNIT = 50, FULL = "#111827", EMPTY = "#6D28D9", COPPER = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex)); }
  function high(n, j) { return -2 * Math.cos(j * Math.PI / (n + 1)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), m = Math.floor(n / 2);
      return { levels: n, width: 2 * high(n, n), step: high(n, m + 1) - high(n, m), say: n < 6 ? "few" : n < 21 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = Math.round(v.n), j, y, full, one, wide = Math.min(20, 400 / n);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [[-2, "α − 2β"], [0, "α"], [2, "α + 2β"]].forEach(function (g) {
        out.push(line("grid", 96, MID + UNIT * g[0], 400, MID + UNIT * g[0], ' stroke-dasharray="5 4"'), text("num", 90, MID + UNIT * g[0] + 4, g[1], "end"));
      });
      for (j = 1; j <= n; j++) {
        y = MID - UNIT * high(n, j); full = 2 * j <= n; one = 2 * j === n + 1;
        out.push(bar(150, y, 330, y, full || one ? FULL : EMPTY, n > 24 ? 1 : 2));
      }
      out.push(text("lab", 342, MID + 54, vi ? "có electron" : "filled", "start"), text("lab", 342, MID - 46, vi ? "còn trống" : "empty", "start"));
      out.push(line("grid", 230 - wide * (n - 1) / 2, 248, 230 + wide * (n - 1) / 2, 248));
      for (j = 0; j < n; j++) out.push('<circle r="' + t.f2(Math.max(2.6, 0.36 * wide)) + '" ' + ink("fill", COPPER) + ' cx="' + t.f2(230 + wide * (j - (n - 1) / 2)) + '" cy="248"/>');
      return out.join("");
    },
  };
})());
