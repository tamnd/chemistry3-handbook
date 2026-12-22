/* P1, chapter 8: an atom of the third row loses electrons one by one, with the measured price of each; see figure.yaml.
   The still picture is figs/P1/p1-08-peel-an-atom.py. */
chbFigure("peel-an-atom", (function () {
  var W = 400, H = 232, NUCLEUS = "#B3471B", OUTER = "#0F6868", CLOUD = "#8FA3B0", RADIUS = [28, 52, 82], CX = 98, CY = 112;
  var X0 = 214, STEP = 30, Y0 = 200, SCALE = 0.72;
  var NAME = { 11: "Na", 12: "Mg", 13: "Al", 14: "Si" };
  var PRICE = {
    11: [5.1391, 47.2864, 71.62, 98.936, 138.404, 172.23], 12: [7.6462, 15.0353, 80.1436, 109.2654, 141.33, 186.76],
    13: [5.9858, 18.8285, 28.4476, 119.9924, 153.8252, 190.49], 14: [8.1517, 16.3458, 33.493, 45.1418, 166.767, 205.279],
  };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var es = PRICE[v.z], outer = v.z - 10, paid = 0, i, left = outer - v.n;
      for (i = 0; i < v.n; i++) paid += es[i];
      return { price: v.n ? es[v.n - 1] : 0, paid: paid, outer: outer, shells: left > 0 ? [2, 8, left] : [2, 8 + left],
        times: v.n > 1 ? Math.round(es[v.n - 1] / es[v.n - 2]) : 0,
        say: !v.n ? "none" : v.n <= outer ? "outer" : v.n === outer + 1 ? "jump" : "inner" };
    },
    draw: function (v, m, t) {
      var out = [], i, h, x, es = PRICE[v.z], vi = t.lang === "vi", hex;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = m.shells.length - 1; i >= 0; i--) {
        out.push('<circle cx="' + CX + '" cy="' + CY + '" r="' + RADIUS[i] + '" fill="' + CLOUD + '" fill-opacity="' + [0.5, 0.34, 0.2][i] +
          '" stroke-width="0.8" ' + ink("stroke", CLOUD) + "/>");
        out.push(text("num", CX, CY + RADIUS[i] - 6, m.shells[i]));
      }
      out.push('<circle cx="' + CX + '" cy="' + CY + '" r="12" ' + ink("fill", NUCLEUS) + "/>");
      out.push('<text x="' + CX + '" y="' + (CY + 3.8) + '" text-anchor="middle" font-size="11" fill="#fff">' + v.z + "+</text>");
      out.push(text("lab", CX, 20, NAME[v.z] + (v.n ? '<tspan dy="-5" font-size="10">' + (v.n > 1 ? v.n : "") + "+</tspan>" : "")));
      // one column for each electron that is gone; all atoms have the same scale
      for (i = 0; i < 6; i++) {
        x = X0 + STEP * i; h = es[i] * SCALE;
        if (i < v.n) {
          hex = i < m.outer ? OUTER : NUCLEUS;
          out.push('<rect x="' + x + '" y="' + t.f2(Y0 - h) + '" width="20" height="' + t.f2(h) + '" fill-opacity="' + (i === v.n - 1 ? 1 : 0.55) +
            '" ' + ink("fill", hex) + "/>");
          out.push(text("num", x + 10, t.f2(Y0 - h - 5), t.num(es[i], es[i] < 100 ? 1 : 0)));
        }
        out.push(text("num", x + 10, Y0 + 14, i + 1));
      }
      out.push('<line class="axis" x1="' + (X0 - 6) + '" y1="' + Y0 + '" x2="' + (X0 + STEP * 6 - 4) + '" y2="' + Y0 + '"/>');
      out.push(text("num", X0 + STEP * 3 - 5, Y0 + 28, vi ? "electron thứ mấy, giá tính bằng eV" : "which electron, price in eV"));
      return out.join("");
    },
  };
})());
