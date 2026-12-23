/* S15, chapter 6: the line of water once, twice and three times, in molecules and in grams.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-06-double-everything.py. */
chbFigure("double-everything", (function () {
  var W = 400, H = 260, MARK = "#0F6868", COUNTS = "#B45309", R = 10, X = [70, 185, 320], BASE = 222, HIGH = 70, FULL = 108.096;   // the longest bar

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, more) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function ball(x, y, r, el) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + (el === "O" ? "#C30503" : "#FFFFFF") + '" stroke="#1F2328" stroke-width="0.8"/>'
      + (el === "O" ? '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (0.28 * r).toFixed(1) + '" fill="#FFFFFF"/>' : "");
  }
  function mol(x, y, r, name) {          // r is the radius of O, and H has 0.72 of it
    var h = 0.72 * r;
    if (name === "H2") return ball(x - 0.56 * r, y, h, "H") + ball(x + 0.56 * r, y, h, "H");
    if (name === "O2") return ball(x - 0.78 * r, y, r, "O") + ball(x + 0.78 * r, y, r, "O");
    return ball(x - 1.06 * r, y + 0.62 * r, h, "H") + ball(x + 1.06 * r, y + 0.62 * r, h, "H") + ball(x, y - 0.2 * r, r, "O");
  }
  function arrow(a, b, y) {
    return '<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + a + '" y1="' + y + '" x2="' + (b - 6) + '" y2="' + y + '"/><path ' + ink("fill", MARK)
      + ' d="M' + b + "," + y + " L" + (b - 7) + "," + (y - 4) + " L" + (b - 7) + "," + (y + 4) + ' Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { h2: v.k * 4.032, o2: v.k * 32, water: v.k * 36.032, say: v.k === 1 ? "once" : v.k === 2 ? "twice" : "three" };
    },
    draw: function (v, m, t) {
      var out = [], n = [2 * v.k, v.k, 2 * v.k], g = [m.h2, m.o2, m.water], names = ["H2", "O2", "H2O"], signs = ["H\u2082", "O\u2082", "H\u2082O"], i, j, cols, h, u;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i < 3; i++) {
        cols = i === 1 ? 1 : 2;
        for (j = 0; j < n[i]; j++) {
          u = X[i] + (cols === 1 ? 0 : (j % 2 ? 22 : -22));
          out.push(mol(u, 20 + 28 * Math.floor(j / cols), R, names[i]));
        }
        out.push(text("lab", X[i], 112, "<tspan " + ink("fill", COUNTS) + ' font-weight="bold">' + n[i] + "</tspan> " + signs[i]));
        h = HIGH * g[i] / FULL;
        out.push('<rect x="' + (X[i] - 22) + '" y="' + (BASE - h).toFixed(2) + '" width="44" height="' + h.toFixed(2) + '" ' + ink("fill", MARK) + ' fill-opacity="0.6"/>');
        out.push(text("lab", X[i], BASE - h - 6, t.num(g[i], 1) + " g") + text("lab", X[i], 240, signs[i]));
      }
      out.push(text("lab", 127, 50, "+") + arrow(228, 262, 46));
      out.push('<line class="axis" x1="20" y1="' + BASE + '" x2="380" y2="' + BASE + '"/>');
      return out.join("");
    },
  };
})());
