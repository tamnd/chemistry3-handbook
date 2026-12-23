/* S15, chapter 7: soda goes into 50 mL of vinegar, and the point walks along the line with the corner.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-07-walk-over-the-corner.py. */
chbFigure("walk-over-the-corner", (function () {
  var W = 440, H = 262, MARK = "#0F6868", LINE = "#B45309", WATER = "#0369A1", X0 = 46, X1 = 256, Y0 = 208, HIGH = 76;
  var ACID = 50.2 * 0.05 / (2 * 12.01 + 4 * 1.008 + 2 * 16.00), SODA = 22.99 + 1.008 + 12.01 + 3 * 16.00, CO2 = 12.01 + 2 * 16.00;   // mol, g/mol, g/mol
  var CORNER = ACID * SODA, FLAT = ACID * CO2;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, more) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" ' + more + "/>"; }
  function X(s) { return X0 + (X1 - X0) * s / 5; }
  function Y(m) { return Y0 - 80 * m; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.s / SODA, made = Math.min(n, ACID), d = ACID - n;
      return { gas: made * CO2, acid: ACID - made, soda: n - made, say: v.s === 0 ? "none" : Math.abs(d) < 0.00005 ? "corner" : d > 0 ? "up" : "flat" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k;
      function bar(x, n, name, hex) {
        var h = HIGH * n / 0.02, i, y, s = "";
        if (n < 0.00005) return text(x, Y0 - 8, "0") + text(x, Y0 + 17, name);
        s += '<rect fill-opacity="0.12" stroke-width="1.4" x="' + (x - 26) + '" y="' + (Y0 - h).toFixed(1) + '" width="52" height="' + h.toFixed(1) + '" fill="' + hex + '" stroke="currentColor"/>';
        for (i = 1; 9 * i < h; i++) { y = Y0 - 9 * i; s += line(x - 26, y, x + 26, y, ink("stroke", hex) + ' stroke-width="1"'); }
        return s + text(x, Y0 - h - 7, t.num(n, 4)) + text(x, Y0 + 17, name);
      }
      /* the graph */
      for (k = 0; k <= 5; k++) out.push(line(X(k), Y0, X(k), Y(2), 'class="grid"') + text(X(k), Y0 + 17, String(k)));
      for (k = 0; k <= 4; k++) out.push(line(X0, Y(k / 2), X1, Y(k / 2), 'class="grid"') + text(X0 - 7, Y(k / 2) + 4, k ? t.num(k / 2, 1) : "0", "end"));
      out.push(line(X0, Y0, X1, Y0, 'class="axis"') + line(X0, Y0, X0, Y(2.1), 'class="axis"'));
      out.push('<polyline fill="none" stroke-width="2.5" ' + ink("stroke", LINE) + ' points="' + [[0, 0], [CORNER, FLAT], [5, FLAT]].map(function (p) { return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); }).join(" ") + '"/>');
      out.push(line(X(v.s), Y0, X(v.s), Y(m.gas), ink("stroke", MARK) + ' stroke-width="1.2" stroke-dasharray="4 3"'));
      out.push("<circle " + ink("fill", MARK) + ' cx="' + X(v.s).toFixed(1) + '" cy="' + Y(m.gas).toFixed(1) + '" r="5.5"/>');
      out.push(text(X0 - 30, 26, "CO\u2082, g", "start") + text((X0 + X1) / 2, 248, "soda, g"));
      /* what is left over */
      out.push(text(355, 26, vi ? "còn dư trong cốc, mol" : "left in the cup, mol"));
      out.push(bar(316, m.acid, "acid", WATER) + bar(394, m.soda, "soda", LINE) + line(282, Y0, 428, Y0, 'class="axis"'));
      return out.join("");
    },
  };
})());
