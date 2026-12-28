/* B2, chapter 4: the ladder of potentials at pH 7. The reader chooses the full form that gives electrons, at the left, and the empty form that
   takes them, at the right. The rows are: empty form, its charge, full form, its charge, and the potential in volts, from Table D of the volume. */
chbFigure("pick-two-rungs", (function () {
  var W = 420, H = 306, BLUE = "#2563EB", X0 = 118, X1 = 302, F = 96.48533212;
  var ROWS = [["acetate", "", "acetaldehyde", "", -0.58], ["H", "+", "H_2", "", -0.41], ["NAD", "+", "NADH", "", -0.32], ["FAD", "", "FADH_2", "", -0.22],
    ["pyruvate", "", "lactate", "", -0.19], ["oxaloacetate", "", "malate", "", -0.17], ["fumarate", "", "succinate", "", 0.03],
    ["ubiquinone", "", "ubiquinol", "", 0.07], ["cytochrome c", "", "cytochrome c", "", 0.25], ["O_2", "", "H_2O_2", "", 0.30], ["O_2", "", "H_2O", "", 0.82]];

  function y(e) { return 30 + 172 * (e + 0.6); }
  function chem(s, q) {
    var out = s.replace(/_(\d)/g, '<tspan dy="3" font-size="8">$1</tspan><tspan dy="-3">\u200b</tspan>');
    return out + (q ? '<tspan dy="-4" font-size="8">' + q + '</tspan><tspan dy="4">\u200b</tspan>' : "");
  }
  function text(c, x, yy, s, anchor) { return '<text class="' + c + '" x="' + x + '" y="' + yy.toFixed(1) + '" text-anchor="' + anchor + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, colour, w, o) {
    return '<line x1="' + x1 + '" y1="' + y1.toFixed(1) + '" x2="' + x2 + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + w + '" stroke-opacity="' + (o || 1) + '"/>';
  }
  function volts(e) { return (e < 0 ? "\u2212" : "+") + Math.abs(e).toFixed(2) + " V"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = Math.round((ROWS[v.taker - 1][4] - ROWS[v.giver - 1][4]) * 100) / 100 + 0, g = e ? -2 * F * e : 0;
      return { volt: e, gibbs: g, say: v.giver === v.taker ? "same" : v.giver === 3 && v.taker === 11 ? "start" : Math.abs(g) < 10 ? "level" : e > 0 ? "down" : "up" };
    },
    draw: function (v, m, t) {
      var out = [], a = ROWS[v.giver - 1], b = ROWS[v.taker - 1], ya = y(a[4]), yb = y(b[4]), vi = t.lang === "vi", i;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line(X0, 26, X0, 288, "currentColor", 1.2), line(X1, 26, X1, 288, "currentColor", 1.2));
      for (i = 0; i < ROWS.length; i++) out.push(line(X0, y(ROWS[i][4]), X1, y(ROWS[i][4]), "currentColor", 0.8, 0.4));
      out.push(line(X0, ya, X0 + 78, ya, "currentColor", 4), line(X1 - 78, yb, X1, yb, "currentColor", 4));
      out.push(text("lab", X0 - 10, ya + 4, chem(a[2], a[3]), "end"), text("lab", X1 + 10, yb + 4, chem(b[0], b[1]), "start"));
      out.push(text("num", X0 - 10, ya + 18, volts(a[4]), "end"), text("num", X1 + 10, yb + 18, volts(b[4]), "start"));
      if (v.giver !== v.taker) {
        // two electrons go from the left rung to the right one, down or up
        var xs = X0 + 58, xe = X1 - 58, down = yb > ya, ys = ya - 1, ye = yb + (down ? -4 : 4), ang = Math.atan2(ye - ys, xe - xs), ink = down ? BLUE : "#DC2626";
        out.push('<line x1="' + (xs + 9) + '" y1="' + ys.toFixed(1) + '" x2="' + xe + '" y2="' + ye.toFixed(1) + '" stroke="' + ink + '" stroke-width="1.8"' + (down ? "" : ' stroke-dasharray="5 4"') + "/>");
        out.push('<polygon points="' + [0, 0.42, -0.42].map(function (d, k) { return (xe - (k ? 9 * Math.cos(ang + d) : 0)).toFixed(1) + "," + (ye - (k ? 9 * Math.sin(ang + d) : 0)).toFixed(1); }).join(" ") + '" fill="' + ink + '"/>');
      }
      [0, 14].forEach(function (d) { out.push('<circle cx="' + (X0 + 44 - d) + '" cy="' + (ya - 8).toFixed(1) + '" r="5.4" fill="' + BLUE + '"/>', line(X0 + 41 - d, ya - 8, X0 + 47 - d, ya - 8, "#fff", 1.3)); });
      out.push(text("lab", 6, 14, vi ? "chất cho" : "gives", "start"), text("lab", W - 6, 14, vi ? "chất nhận" : "takes", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
