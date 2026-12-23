/* Q1, chapter 12: a polygon in a circle of radius 2 stands on one corner, and the height of each corner is a level, x = 2 cos(2 pi j/N).
   See figure.yaml. */
chbFigure("turn-the-polygon", (function () {

  var W = 460, H = 262, CX = 140, MID = 131, UNIT = 52, HEX = "#1D4ED8";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex)); }
  function place(n, j) { return 2 * Math.cos(2 * Math.PI * j / n); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n);
      return { top: place(n, Math.floor(n / 2)), zeros: n % 4 ? 0 : 2, say: n % 2 ? "odd" : n % 4 ? "even" : "zeros" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", n = Math.round(v.n), j, p = [], y, x;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<circle fill="' + HEX + '" fill-opacity="0.07" stroke-width="1.4" ' + ink("stroke", HEX) + ' cx="' + CX + '" cy="' + MID + '" r="' + 2 * UNIT + '"/>');
      out.push(line("grid", CX - 2 * UNIT - 14, MID, 304, MID, ' stroke-dasharray="5 4"'), text("num", CX - 2 * UNIT - 20, MID + 4, "α", "end"));
      for (j = 0; j < n; j++) p.push([CX + 2 * UNIT * Math.sin(2 * Math.PI * j / n), MID + UNIT * place(n, j)]);
      p.forEach(function (q, k) { var r = p[(k + 1) % n]; out.push(bar(q[0], q[1], r[0], r[1], "#111827", 2)); });
      p.forEach(function (q) { out.push('<circle r="5" ' + ink("fill", HEX) + ' cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '"/>'); });
      for (j = 0; j <= Math.floor(n / 2); j++) {
        x = place(n, j); y = MID + UNIT * x;
        out.push(line("", CX + 2 * UNIT * Math.sin(2 * Math.PI * j / n) + 7, y, 306, y, ' stroke-width="0.9" stroke-dasharray="1.5 3" ' + ink("stroke", HEX)));
        if (j === 0 || 2 * j === n) out.push(bar(339, y, 371, y, "#111827", 2.4));
        else out.push(bar(318, y, 350, y, "#111827", 2.4), bar(360, y, 392, y, "#111827", 2.4));
        out.push(text("num", 402, y + 4, t.num(x, Math.abs(x - Math.round(x)) < 1e-9 ? 0 : 3), "start"));
      }
      out.push(text("lab", 402, 14, "<tspan font-style=\"italic\">x</tspan>", "start"));
      return out.join("");
    },
  };
})());
