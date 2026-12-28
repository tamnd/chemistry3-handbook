/* P10, chapter 3: the chain from uranium-238 to lead-206 on the map of nuclides, one stair at a time; see figure.yaml. STEP has the ray of each stair.
   Still picture: figs/P10/p10-03-chain.py with figs/P10/_staircase.py. */
chbFigure("uranium-staircase", (function () {
  var W = 440, H = 320, X0 = 60, X1 = 420, Y0 = 268, Y1 = 28, ALPHA = "#A16207", BETA = "#1D4ED8", GREY = "#6B7280";
  var STEP = "abbaaaaabbabba", SIGN = { 92: "U", 91: "Pa", 90: "Th", 89: "Ac", 88: "Ra", 87: "Fr", 86: "Rn", 85: "At", 84: "Po", 83: "Bi", 82: "Pb" };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function line(x1, y1, x2, y2, a) { return "<line " + a + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function px(n) { return X0 + (n - 123.4) / 23.2 * (X1 - X0); }
  function py(z) { return Y0 - (z - 81.4) / 11 * (Y0 - Y1); }
  function at(k) {
    var z = 92, n = 146, i, a = 0, b = 0;
    for (i = 0; i < k - 1; i += 1) {
      if (STEP.charAt(i) === "a") { z -= 2; n -= 2; a += 1; } else { z += 1; n -= 1; b += 1; }
    }
    return { z: z, n: n, a: a, b: b, mass: z + n };
  }
  function shade(k) { return k === 15 ? GREY : STEP.charAt(k - 1) === "a" ? ALPHA : BETA; }
  function arrow(p, q, hex) {
    var x1 = px(p.n), y1 = py(p.z), x2 = px(q.n), y2 = py(q.z), l = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / l, uy = (y2 - y1) / l, r = 11.5, tx = x2 - ux * r, ty = y2 - uy * r;
    return line(x1 + ux * r, y1 + uy * r, tx - ux * 5, ty - uy * 5, 'stroke-width="2.2" ' + ink("stroke", hex)) + '<path ' + ink("fill", hex) + ' d="M' + tx.toFixed(1) + " " + ty.toFixed(1) +
      "L" + (tx - 7 * ux - 3.5 * uy).toFixed(1) + " " + (ty - 7 * uy + 3.5 * ux).toFixed(1) + "L" + (tx - 7 * ux + 3.5 * uy).toFixed(1) + " " + (ty - 7 * uy - 3.5 * ux).toFixed(1) + 'Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = at(v.stair);
      return { protons: p.z, neutrons: p.n, mass: p.mass, alphas: p.a, betas: p.b, say: "stair-" + v.stair };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, p, now;
      for (k = 82; k <= 92; k += 1) out.push(line(X0 - 6, py(k), X1, py(k), 'stroke-opacity="0.2" ' + ink("stroke", GREY)), text("num", X0 - 12, py(k) + 4, SIGN[k] + " " + k, "end"));
      for (k = 124; k <= 146; k += 4) out.push(text("num", px(k), Y0 + 18, String(k)));
      out.push(text("lab", 8, 14, vi ? "số proton" : "protons", "start"), text("lab", (X0 + X1) / 2, 308, vi ? "số neutron" : "number of neutrons"));
      out.push(text("lab", 100, 58, vi ? "alpha: xuống 2, sang trái 2" : "alpha: 2 down, 2 to the left", "start").replace("<text", "<text " + ink("fill", ALPHA)));
      out.push(text("lab", 100, 76, vi ? "beta: lên 1, sang trái 1" : "beta: 1 up, 1 to the left", "start").replace("<text", "<text " + ink("fill", BETA)));
      for (k = 1; k < v.stair; k += 1) out.push(arrow(at(k), at(k + 1), shade(k)));
      for (k = 1; k <= 15; k += 1) {
        p = at(k);
        now = k === v.stair;
        out.push('<circle cx="' + px(p.n).toFixed(1) + '" cy="' + py(p.z).toFixed(1) + '" r="' + (now ? 12.5 : 10.5) + '" ' + (k > v.stair ? 'fill="none" stroke-opacity="0.45" stroke-dasharray="3 2.5" ' :
          'fill="' + shade(k) + '" fill-opacity="' + (now ? 0.45 : 0.16) + '" ') + 'stroke-width="' + (now ? 3 : 1.6) + '" ' + ink("stroke", k > v.stair ? GREY : shade(k)) + "/>");
        if (k <= v.stair) out.push(text("num", px(p.n), py(p.z) + 4, String(p.mass)));
      }
      return out.join("");
    },
  };
})());
