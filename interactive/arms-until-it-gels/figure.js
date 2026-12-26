/* M1, chapter 6: one tree of units with three arms, and the bar for a link. The still twin is figs/M1/m1-06-tree-at-three-conversions.py.
   DICE has one random number for each arm that leads from one generation to the next one. */
chbFigure("arms-until-it-gels", (function () {
  var W = 440, H = 330, CX = 165, CY = 165, STEP = 30, DEEP = 5;
  var BLUE = "#1D4ED8", BROWN = "#C2410C", GREY = "#6B7280";
  var DICE = [
    [0.58, 0.48, 0.06],
    [0.44, 0.14, 0.38, 0.81, 0.18, 0.5],
    [0.03, 0.47, 0.26, 0.8, 0.39, 0.75, 0.64, 0.24, 0.06, 0.21, 0.14, 0.06],
    [0.06, 0.53, 0.75, 0.08, 0.71, 0.1, 0.67, 0.57, 0.77, 0.54, 0.74, 0.39, 0.3, 0.54, 0.51, 0.95, 0.14, 0.95, 0.69, 0.99, 0.97, 0.39, 0.45, 0.85],
    [0.85, 0.02, 0.74, 0.12, 0.24, 0.55, 0.69, 0.28, 0.7, 0.67, 0.19, 0.11, 0.54, 0.07, 0.45, 0.83, 0.01, 0.83, 0.4, 0.69, 0.83, 0.95, 0.89, 0.09, 0.1, 0.48, 0.79, 0.15, 0.47, 0.58, 0.46, 0.71, 0.58, 0.64, 0.32, 0.64, 0.78, 0.56, 0.43, 0.26, 0.18, 0.74, 0.45, 0.5, 0.49, 0.08, 0.78, 0.73]
  ];
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))'; }
  function text(c, x, y, s, at, hex) {
    return '<text class="' + c + '" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }
  function place(g, i) {
    var a = g ? Math.PI / 2 + 2 * Math.PI * (i + 0.5) / DICE[g - 1].length : 0;
    return [CX + g * STEP * Math.cos(a), CY - g * STEP * Math.sin(a)];
  }
  function reach(p) {                                          // which units can be reached from the middle, for each generation
    var got = [[true]], g, i;
    for (g = 1; g <= DEEP; g++) {
      got.push([]);
      for (i = 0; i < DICE[g - 1].length; i++) got[g].push(DICE[g - 1][i] < p && got[g - 1][g === 1 ? 0 : Math.floor(i / 2)]);
    }
    return got;
  }
  function count(row) { return row.filter(function (q) { return q; }).length; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.done / 100, got = reach(p);
      return { ways: 2 * p, together: got.reduce(function (s, row) { return s + count(row); }, 0), edge: count(got[DEEP]), say: v.done < 50 ? "below" : v.done === 50 ? "at" : "above" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = v.done / 100, got = reach(p), dots = [], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], g, i, a, b, hot;
      for (g = 1; g <= DEEP; g++) {
        for (i = 0; i < DICE[g - 1].length; i++) {
          b = place(g, i);
          hot = got[g][i];
          if (DICE[g - 1][i] < p) {
            a = place(g - 1, g === 1 ? 0 : Math.floor(i / 2));
            out.push('<line x1="' + f1(a[0]) + '" y1="' + f1(a[1]) + '" x2="' + f1(b[0]) + '" y2="' + f1(b[1]) + '" stroke-width="' + (hot ? 2.6 : 1.2) + '" style="' + ink("stroke", hot ? BLUE : GREY) + '"/>');
          }
          dots.push('<circle cx="' + f1(b[0]) + '" cy="' + f1(b[1]) + '" r="4.2" stroke-width="1.1" style="' + ink("stroke", hot ? BLUE : GREY) + ";" + (hot ? ink("fill", BLUE) : "fill:var(--paper, #fff)") + '"/>');
        }
      }
      out = out.concat(dots);
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="6.5" style="' + ink("fill", BROWN) + '"/>');
      out.push(text("lab", 434, 24, vi ? "số mắt mỗi thế hệ" : "units per generation", "end"));
      for (g = 0; g <= DEEP; g++) {
        out.push(text("num", 352, 62 + 24 * g, String(g + 1)));
        out.push('<rect x="362" y="' + (52 + 24 * g) + '" width="' + f1(1.1 * count(got[g])) + '" height="13" style="' + ink("fill", g ? BLUE : BROWN) + '"/>');
        out.push(text("num", 367 + 1.1 * count(got[g]), 62 + 24 * g, String(count(got[g])), "start"));
      }
      return out.join("");
    },
  };
})());
