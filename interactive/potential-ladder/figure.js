/* P2, chapter 11: the ladder of standard potentials. Twenty rungs at their heights, minus at the top, so that an
   electron falls. The reader chooses a left half and a right half. The rows are: taker, its charge, giver, its charge,
   the electrons of the half and the potential in volts, computed from thermo/nbs270.yaml. */
chbFigure("potential-ladder", (function () {
  var W = 420, H = 312, TEAL = "#0F6868", X0 = 112, X1 = 308;
  var ROWS = [
    ["Na", "+", "Na", "", 1, -2.7145], ["Mg", "2+", "Mg", "", 2, -2.3568], ["Al", "3+", "Al", "", 3, -1.6756],
    ["Zn", "2+", "Zn", "", 2, -0.7621], ["Fe", "2+", "Fe", "", 2, -0.4089], ["Pb", "2+", "Pb", "", 2, -0.1266],
    ["H", "+", "H2", "", 2, 0], ["AgCl", "", "Ag", "", 1, 0.2222], ["Cu", "2+", "Cu", "", 2, 0.3394],
    ["I2", "", "I", "-", 2, 0.5345], ["O2", "", "H2O2", "", 2, 0.6946], ["Fe", "3+", "Fe", "2+", 1, 0.769],
    ["Ag", "+", "Ag", "", 1, 0.7992], ["Br2", "", "Br", "-", 2, 1.0775], ["O2", "", "H2O", "", 4, 1.2288],
    ["Cl2", "", "Cl", "-", 2, 1.3601], ["MnO4", "-", "Mn", "2+", 5, 1.512], ["PbO2", "", "PbSO4", "", 2, 1.687],
    ["H2O2", "", "H2O", "", 2, 1.7631], ["F2", "", "F", "-", 2, 2.8895]];

  function y(e) { return 152 + 46 * e; }
  function gcd(a, b) { return b ? gcd(b, a % b) : a; }
  function chem(s, q) {
    var out = s.replace(/(\d)/g, '<tspan dy="3" font-size="8">$1</tspan><tspan dy="-3">\u200b</tspan>');
    return out + (q ? '<tspan dy="-4" font-size="8">' + q.replace("-", "\u2212") + '</tspan><tspan dy="4">\u200b</tspan>' : "");
  }
  function text(c, x, yy, s, anchor, more) {
    return '<text class="' + c + '" x="' + x + '" y="' + yy.toFixed(1) + '" text-anchor="' + anchor + '"' + (more || "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, colour, w) {
    return '<line x1="' + x1 + '" y1="' + y1.toFixed(1) + '" x2="' + x2 + '" y2="' + y2.toFixed(1) + '" stroke="' + colour + '" stroke-width="' + w + '"/>';
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = ROWS[v.left - 1], b = ROWS[v.right - 1], e = b[5] - a[5];
      return { volt: Math.round(e * 1e4) / 1e4, n: a[4] * b[4] / gcd(a[4], b[4]),
        say: v.left === v.right ? "same" : v.left === 4 && v.right === 9 ? "start" : v.left === 11 && v.right === 19 ? "peroxide" : e > 0 ? "down" : "up" };
    },
    draw: function (v, m, t) {
      var out = [], i, a = ROWS[v.left - 1], b = ROWS[v.right - 1], ya = y(a[5]), yb = y(b[5]), vi = t.lang === "vi";
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = -3; i <= 3; i++) out.push(line(X0 - 4, y(i), X0, y(i), "currentColor", 1), line(X1, y(i), X1 + 4, y(i), "currentColor", 1));
      out.push(line(X0, 8, X0, 306, "currentColor", 1.2), line(X1, 8, X1, 306, "currentColor", 1.2));
      for (i = 0; i < 20; i++) out.push('<line x1="' + X0 + '" y1="' + y(ROWS[i][5]).toFixed(1) + '" x2="' + X1 + '" y2="' + y(ROWS[i][5]).toFixed(1) + '" stroke="currentColor" stroke-width="' + (i === 6 ? 1.6 : 0.7) + '" stroke-opacity="' + (i === 6 ? 0.8 : 0.35) + '"/>');
      out.push(line(X0, ya, X0 + 84, ya, "currentColor", 4), line(X1 - 84, yb, X1, yb, "currentColor", 4));
      out.push(text("lab", X0 - 10, ya + 4, chem(a[0], a[1]) + " / " + chem(a[2], a[3]), "end"), text("lab", X1 + 10, yb + 4, chem(b[0], b[1]) + " / " + chem(b[2], b[3]), "start"));
      out.push(text("num", X0 - 10, ya + 18, a[5].toFixed(2).replace("-", "\u2212") + " V", "end"), text("num", X1 + 10, yb + 18, b[5].toFixed(2).replace("-", "\u2212") + " V", "start"));
      if (v.left !== v.right) {
        // two electrons on the higher rung, and the fall to the lower one
        var down = m.volt > 0, xs = down ? X0 + 62 : X1 - 62, xe = down ? X1 - 62 : X0 + 62, ys = Math.min(ya, yb), ye = Math.max(ya, yb), s = down ? 1 : -1;
        var x2 = xe, y2 = Math.max(ye - 5, ys + 1), ang = Math.atan2(y2 - ys, x2 - xs);
        out.push(line(xs + 8 * s, ys - 2, x2, y2, TEAL, 1.6),
          '<polygon points="' + [0, 0.42, -0.42].map(function (d, k) { return k ? (x2 - 9 * Math.cos(ang + d)).toFixed(1) + "," + (y2 - 9 * Math.sin(ang + d)).toFixed(1) : x2 + "," + y2.toFixed(1); }).join(" ") + '" fill="' + TEAL + '"/>');
        [0, 13].forEach(function (d) {
          var x = xs - s * d;
          out.push('<circle cx="' + x + '" cy="' + (ys - 8).toFixed(1) + '" r="5.4" fill="' + TEAL + '"/>', line(x - 3, ys - 8, x + 3, ys - 8, "#fff", 1.3));
        });
      }
      out.push(text("lab", 6, 14, vi ? "trái" : "left", "start"), text("lab", W - 6, 14, vi ? "phải" : "right", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
