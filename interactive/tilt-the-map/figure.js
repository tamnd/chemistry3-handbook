/* I1, chapter 3: the map of chlorine tilts with the pH. See figure.yaml. */
chbFigure("tilt-the-map", (function () {
  var W = 440, H = 290, PULL = "#1D4ED8", HILL = "#B3471B", VALLEY = "#0F6868", S = 0.05916;
  // for each number: the species with its height at pH 0 and the H+ in its step
  var ALL = [[-1, [["Cl⁻", -1.3601, 0]]], [0, [["Cl₂", 0, 0]]], [1, [["HClO", 1.6296, 1], ["ClO⁻", 2.0763, 2]]], [3, [["HClO₂", 4.9765, 3], ["ClO₂⁻", 5.0936, 4]]], [5, [["ClO₃⁻", 7.2906, 6]]], [7, [["ClO₄⁻", 9.7424, 8]]]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, at, cls) { return '<text class="' + (cls || "lab") + '" text-anchor="' + (at || "start") + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function X(z) { return 78 + (z + 1) * 41; }
  function Y(h) { return 24 + (10.6 - h) * 18.4; }
  function points(ph) {
    return ALL.map(function (r) {
      var best = null;
      r[1].forEach(function (s) { var h = s[1] - S * s[2] * ph; if (!best || h < best[2]) best = [r[0], s[0], h]; });
      return best;
    });
  }
  function trace(p, style) { return '<polyline points="' + p.map(function (q) { return X(q[0]) + "," + Y(q[2]).toFixed(1); }).join(" ") + '" style="fill:none;' + style + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = points(v.ph);
      return { right: p[2][2], left: -p[0][2], say: p[2][2] > -p[0][2] ? "valley" : "hill" };
    },
    draw: function (v, m, t) {
      var p = points(v.ph), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      for (i = -2; i <= 10; i += 2) {
        out.push('<line class="grid" x1="56" y1="' + Y(i).toFixed(1) + '" x2="' + (W - 12) + '" y2="' + Y(i).toFixed(1) + '"/>');
        out.push(word(50, Y(i) + 4, (i < 0 ? "−" : "") + Math.abs(i), "end", "num"));
      }
      for (i = -1; i <= 7; i++) out.push(word(X(i), H - 14, (i < 0 ? "−" : i ? "+" : "") + Math.abs(i), "middle", "num"));
      out.push(word(12, 14, "h (V)", "start", "num"), word(W - 14, Y(-1.1), "pH " + t.num(v.ph, 1), "end"));
      out.push(trace(points(0), "stroke-width:1.4;stroke-opacity:0.4;stroke-dasharray:5 4;stroke:var(--ink, #1a1a1a)"), trace(p, "stroke-width:2.8;" + ink("stroke", PULL)));
      p.forEach(function (q, k) {
        var hex = k === 1 ? (m.say === "hill" ? HILL : VALLEY) : PULL, side = k === 0 ? 1 : 0;
        out.push('<circle cx="' + X(q[0]) + '" cy="' + Y(q[2]).toFixed(1) + '" r="' + (k === 1 ? 7 : 4.6) + '" style="stroke-width:2.6;' + ink("stroke", hex) + ";" + (k === 1 && m.say === "valley" ? "fill:var(--paper, #ffffff)" : ink("fill", hex)) + '"/>');
        out.push(word(X(q[0]) + (side ? 10 : -7), Y(q[2]) + (side ? 14 : -10), q[1], side ? "start" : "end"));
      });
      return out.join("");
    }
  };
})());
