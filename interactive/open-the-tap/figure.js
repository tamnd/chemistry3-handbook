/* S15, chapter 11: NaOH runs into hydrochloric acid, the H+ go down, and the pink comes when they are gone.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-11-open-the-tap.py. */
chbFigure("open-the-tap", (function () {
  var W = 440, H = 270, MARK = "#0F6868", LINE = "#B45309", BLUE = "#1D4ED8", WATER = "#0369A1";
  var ACID = 1.75, BASE = 0.1, EACH = 0.125, END = 17.5;                 // mmol of H+, mol/L of NaOH, mmol for one dot, mL
  var X0 = 236, X1 = 416, Y0 = 208, UP = 78;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function line(x1, y1, x2, y2, more) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" ' + more + "/>"; }
  function X(v) { return X0 + (X1 - X0) * v / 25; }
  function Y(n) { return Y0 - UP * n; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = (END - v.v) * BASE;
      if (Math.abs(d) < 1e-9) d = 0;
      return { acid: Math.max(d, 0), base: Math.max(-d, 0), say: v.v === 0 ? "none" : d > 0 ? "acid" : d === 0 ? "equal" : "over" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", k, i, x = 96, y;
      var edge = 'stroke="currentColor" stroke-width="1.5" fill="none"', top = 26, high = 86, level = top + high * v.v / 50;
      /* the tube with its scale */
      out.push('<rect x="' + (x - 9) + '" y="' + level.toFixed(1) + '" width="18" height="' + (122 - level).toFixed(1) + '" fill="' + WATER + '" fill-opacity="0.18"/>');
      out.push('<path ' + edge + ' d="M' + (x - 9) + " 16V122L" + (x - 3) + " 128V146M" + (x + 9) + " 16V122L" + (x + 3) + ' 128V146"/>');
      out.push('<rect x="' + (x - 9) + '" y="131" width="18" height="7" fill="currentColor"/>' + line(x + 9, 134.5, x + 20, 134.5, edge));
      for (k = 0; k <= 50; k += 10) out.push(line(x - 9, top + high * k / 50, x - 1, top + high * k / 50, 'stroke="currentColor" stroke-width="1"') + (k % 50 === 0 ? text(x - 14, top + high * k / 50 + 4, String(k), "end") : ""));
      out.push(line(x - 9, level, x + 9, level, ink("stroke", WATER) + ' stroke-width="1.6"') + text(x + 16, level + 4, t.num(v.v, 1) + " mL", "start"));
      /* the flask: no colour while acid is there, then pink, and more pink with more OH- */
      var pink = m.base === 0 ? 0 : 0.28 + 0.62 * Math.min(m.base / 0.25, 1), z = 196 - 0.5 * v.v, w = 50 - (244 - z) * 0.5;
      out.push('<path d="M' + (x - w).toFixed(1) + " " + z.toFixed(1) + "L" + (x - 50) + " 244Q" + (x - 50) + " 250 " + (x - 44) + " 250H" + (x + 44) + "Q" + (x + 50) + " 250 " + (x + 50) + " 244L" + (x + w).toFixed(1) + " " + z.toFixed(1) + 'Z" '
        + (pink ? 'fill="#EE7FB4" fill-opacity="' + pink.toFixed(2) + '"' : 'fill="' + WATER + '" fill-opacity="0.12"') + "/>");
      out.push('<path ' + edge + ' d="M' + (x - 15) + " 150V174L" + (x - 50) + " 244Q" + (x - 50) + " 250 " + (x - 44) + " 250H" + (x + 44) + "Q" + (x + 50) + " 250 " + (x + 50) + " 244L" + (x + 15) + ' 174V150"/>');
      /* one dot for each full or begun 0.125 mmol */
      var plus = m.acid > 0, left = Math.ceil((plus ? m.acid : m.base) / EACH - 1e-9);
      [5, 4, 3, 2].forEach(function (most, row) {
        var n = Math.min(most, left);
        for (i = 0; i < n; i++) {
          var u = x + (i - (n - 1) / 2) * 16;
          y = 240 - 14.5 * row;
          out.push('<circle cx="' + u.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="6.4" stroke="currentColor" stroke-width="1" fill="' + (plus ? "#FFFFFF" : "#1F2937") + '"/>');
          out.push('<path stroke-width="1.4" stroke="' + (plus ? "#1F2937" : "#FFFFFF") + '" d="M' + (u - 3.4).toFixed(1) + " " + y.toFixed(1) + "h6.8" + (plus ? "M" + u.toFixed(1) + " " + (y - 3.4).toFixed(1) + "v6.8" : "") + '"/>');
        }
        left -= n;
      });
      /* the graph with the corner */
      for (k = 0; k <= 25; k += 5) out.push(line(X(k), Y0, X(k), Y(2), 'class="grid"') + text(X(k), Y0 + 17, String(k)));
      for (k = 0; k <= 2; k++) out.push(line(X0, Y(k), X1, Y(k), 'class="grid"') + text(X0 - 7, Y(k) + 4, String(k), "end"));
      out.push(line(X0, Y0, X1, Y0, 'class="axis"') + line(X0, Y0, X0, Y(2.1), 'class="axis"'));
      out.push('<polyline fill="none" stroke-width="2.5" ' + ink("stroke", LINE) + ' points="' + [[0, ACID], [END, 0], [25, 0]].map(function (p) { return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); }).join(" ") + '"/>');
      out.push('<polyline fill="none" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", BLUE) + ' points="' + [[END, 0], [25, 0.75]].map(function (p) { return X(p[0]).toFixed(1) + "," + Y(p[1]).toFixed(1); }).join(" ") + '"/>');
      out.push("<circle " + ink("fill", MARK) + ' cx="' + X(v.v).toFixed(1) + '" cy="' + Y(plus ? m.acid : m.base).toFixed(1) + '" r="5.5"/>');
      out.push(text(X0 - 14, 26, "mmol", "start") + text(X(5) + 14, Y(1.42), "H\u207A", "start") + text(X(25) - 20, Y(0.8), "OH\u207B", "end"));
      out.push(text((X0 + X1) / 2, 248, vi ? "NaOH từ ống, mL" : "NaOH from the tube, mL"));
      return out.join("");
    },
  };
})());
