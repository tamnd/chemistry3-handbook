/* A1, chapter 6: one plus ion with 61 neighbours in 0.1 mol/L of salt, one moment; see figure.yaml. The places [x, y, z, sign] in nm are those
   that figs/A1/a1-06-cloud-in-space.py prints. */
chbFigure("cloud-in-space", (function () {
  var IONS = [[-2.1,0.34,-0.47,-1],[-3.42,-0.39,-1.47,-1],[-2.55,-0.78,2.37,-1],[0.92,-3.9,1.41,-1],[-0.96,0.28,-3.06,-1],[-4.04,-0.93,0.61,-1],[3.72,1.14,-2.09,-1],[1.04,-2.25,-3.12,-1],[3.46,0.99,-1.45,-1],[-0.58,-1.3,-2.74,-1],[-4.54,-1.36,0.33,-1],[0.42,0.33,0.88,-1],[-0.65,-3.82,1.8,-1],[-0.06,4.71,-0.28,-1],[-0.97,-0.22,-2.5,-1],[-1.1,0.79,3.17,-1],[1.06,-0.25,0.34,-1],[-0.33,2.35,4.17,-1],[2.16,-3.25,0.65,-1],[0.44,0.02,-0.99,-1],[1.64,3.34,-2.71,-1],[-1.1,-2,2.62,-1],[3.43,-1.93,-0.27,-1],[2.49,-1.11,-1.14,-1],[-1.05,3.69,-1.16,-1],[0.47,1.75,2.5,-1],[-4.21,-2.24,0.33,-1],[-1.49,-2.6,1.94,-1],[-3.42,-2.77,1.39,-1],[3.46,2.68,1.32,-1],[1.4,-2.45,-1.44,-1],[-0.18,-1.94,-3.35,1],[2.72,1.59,3.74,1],[-1.03,1.13,-0.12,1],[3.21,-0.5,0.76,1],[-3.24,3.53,-1.03,1],[-1.56,-0.56,3.58,1],[-0.94,-3.33,2.52,1],[3.65,-3,-0.23,1],[-2.35,-3.52,-1.09,1],[-0.8,2.22,-3.24,1],[1.77,1.5,-2.29,1],[1.5,2.96,-0.85,1],[1.1,0.74,2.06,1],[-2.01,3.21,-2.77,1],[1.59,1.46,1.61,1],[2.69,0.13,2.78,1],[-2.7,-2.76,-1.18,1],[3.17,0.79,-0.62,1],[1,-2.56,1.73,1],[0.58,2.86,1.46,1],[-0.31,-0.3,-4.72,1],[0.89,-0.74,4.72,1],[1.6,4.23,-0.96,1],[-1.41,4.03,-2.17,1],[0.53,-1.46,-0.99,1],[0.2,-2.25,2.28,1],[-0.64,-3.39,-2.85,1],[-0.45,3.35,2.04,1],[-1.26,-3.63,-0.87,1],[1.84,3.9,2.32,1]];
  var S = chbSpace, W = 400, H = 250, X = 200, Y = 126, K = 23.5, REACH = 4.95, PLUS = "#B45309", MINUS = "#1D4ED8";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function far(p) { return Math.sqrt(p[0] * p[0] + p[1] * p[1] + p[2] * p[2]); }
  function sign(x, y, a, s, colour, w) {
    return '<path fill="none" stroke-width="' + w + '" ' + colour + ' d="M' + (x - a).toFixed(1) + " " + y.toFixed(1) + "h" + (2 * a).toFixed(1)
      + (s > 0 ? "M" + x.toFixed(1) + " " + (y - a).toFixed(1) + "v" + (2 * a).toFixed(1) : "") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = 0, b = 0;
      IONS.forEach(function (p) { if (far(p) <= v.ball + 1e-9) { if (p[3] < 0) a++; else b++; } });
      var c = 1 + b - a;
      return { minus: a, plus: b, charge: c, say: a + b === 0 ? "empty" : c > 0 ? "less" : c === 0 ? "even" : "over" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<circle cx="' + X + '" cy="' + Y + '" r="' + (K * REACH).toFixed(1) + '" fill="none" stroke-width="1" ' + ink("stroke", "#9CA3AF") + "/>");
      out.push('<circle cx="' + X + '" cy="' + Y + '" r="' + (K * v.ball).toFixed(1) + '" fill="' + MINUS + '" fill-opacity="0.08" stroke-width="1.3" stroke-dasharray="5 4" ' + ink("stroke", MINUS) + "/>");
      var all = IONS.map(function (p) { return { at: S.view(p, v.turn, v.tilt), s: p[3], near: far(p) <= v.ball + 1e-9 }; });
      all.push({ at: [0, 0, 0], s: 0 });
      all.sort(function (p, q) { return p.at[2] - q.at[2]; });
      all.forEach(function (p) {
        var x = X + K * p.at[0], y = Y - K * p.at[1], hex = p.s < 0 ? MINUS : PLUS, r = p.s === 0 ? 9.5 : 6.6 * (1 + 0.45 * p.at[2] / REACH);
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + hex + '" fill-opacity="' + (p.s === 0 ? 1 : p.near ? 0.45 : 0.12)
          + '" stroke-width="' + (p.near || p.s === 0 ? 1.6 : 0.8) + '" ' + ink("stroke", hex) + "/>");
        out.push(sign(x, y, 0.5 * r, p.s === 0 ? 1 : p.s, p.s === 0 ? 'stroke="#ffffff"' : ink("stroke", hex), p.near || p.s === 0 ? 1.7 : 1));
      });
      return out.join("");
    }
  };
})());
