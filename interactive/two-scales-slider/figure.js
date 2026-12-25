/* O3, chapter 4: one acid at a time on the ruler of water and on the ruler of DMSO. See figure.yaml. A formula is a list of atoms [x, y, letters, minus] in bond
   lengths, with y up, and a list of bonds [from, to, order, side of the second line]. */
chbFigure("two-scales-slider", (function () {
  var W = 470, H = 232, X0 = 186, X1 = 452, Y1 = 66, Y2 = 170, BLUE = "#1D4ED8", TEAL = "#0F6868", RED = "#BE123C", BOND = 27;

  function ring(n, r, start) {
    var a = [], k;
    for (k = 0; k < n; k++) a.push([r * Math.cos((start + 360 * k / n) * Math.PI / 180), r * Math.sin((start + 360 * k / n) * Math.PI / 180)]);
    return a;
  }
  var SIX = ring(6, 1, 90), SIXB = [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 2], [4, 5, 1], [5, 0, 2]];
  function aromatic(atoms, bonds) { return { atoms: SIX.concat(atoms), bonds: SIXB.concat(bonds), ring: 6 }; }
  var ACIDS = [
    { en: "methanol", ion: "methoxide", vi: "methanol", water: 15.5, dmso: 29.0, say: "sharp", atoms: [[-0.6, 0, "H₃C"], [0.6, 0, "O", 1]], bonds: [[0, 1, 1]] },
    { en: "ethanol", ion: "ethoxide", vi: "ethanol", water: 15.93, dmso: 29.8, say: "sharp", atoms: [[-0.87, -0.25], [0, 0.25], [0.87, -0.25, "O", 1]], bonds: [[0, 1, 1], [1, 2, 1]] },
    { en: "trifluoroethanol", ion: "trifluoroethoxide", vi: "trifluoroethanol", water: 12.37, dmso: 23.5, say: "sharp", atoms: [[-0.95, -0.25, "F₃C"], [0, 0.25], [0.87, -0.25, "O", 1]],
      bonds: [[0, 1, 1], [1, 2, 1]] },
    { en: "phenol", ion: "phenoxide", vi: "phenol", water: 9.994, dmso: 18.0, say: "shared", atoms: aromatic([[0, 2, "O", 1]]).atoms, bonds: SIXB.concat([[0, 6, 1]]), ring: 6 },
    { en: "acetic acid", ion: "acetate", vi: "acetic acid", water: 4.757, dmso: 12.6, say: "shared", atoms: [[-0.87, -0.5], [0, 0], [0, 1, "O"], [0.87, -0.5, "O", 1]],
      bonds: [[0, 1, 1], [1, 2, 2, 0], [1, 3, 1]] },
    { en: "benzoic acid", ion: "benzoate", vi: "benzoic acid", water: 4.205, dmso: 11.1, say: "shared", atoms: aromatic([[0, 2], [-0.87, 2.5, "O"], [0.87, 2.5, "O", 1]]).atoms,
      bonds: SIXB.concat([[0, 6, 1], [6, 7, 2, 0], [6, 8, 1]]), ring: 6 },
    { en: "4-nitrophenol", ion: "4-nitrophenolate", vi: "4-nitrophenol", water: 7.156, dmso: 10.8, say: "wide",
      atoms: aromatic([[0, 2, "O", 1], [0, -2, "N", 0, 1], [-0.87, -2.5, "O"], [0.87, -2.5, "O", 1]]).atoms, bonds: SIXB.concat([[0, 6, 1], [3, 7, 1], [7, 8, 2, 0], [7, 9, 1]]), ring: 6 },
    { en: "benzenethiol", ion: "benzenethiolate", vi: "benzenethiol", water: 6.615, dmso: 10.3, say: "wide", atoms: aromatic([[0, 2, "S", 1]]).atoms, bonds: SIXB.concat([[0, 6, 1]]), ring: 6 },
    { en: "cyclopentadiene", ion: "cyclopentadienide", vi: "cyclopentadiene", water: 15, dmso: 18.0, say: "wide",
      atoms: ring(5, 0.85, 90).map(function (p, k) { return k ? p : [p[0], p[1], "", 1]; }), bonds: [[0, 1, 1], [1, 2, 2], [2, 3, 1], [3, 4, 2], [4, 0, 1]], ring: 5 },
    { en: "ammonium ion", ion: "ammonia", vi: "ion ammonium", water: 9.2, dmso: 10.5, say: "neutral", atoms: [[0, 0, "NH₃"]], bonds: [] },
    { en: "anilinium ion", ion: "aniline", vi: "ion anilinium", water: 4.603, dmso: 3.8, say: "neutral", atoms: aromatic([[0, 2, "NH₂"]]).atoms, bonds: SIXB.concat([[0, 6, 1]]), ring: 6 }];
  var LETTER = { O: "#C30503", N: "#0353C9", S: "#8A6D00" };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function stroke(x1, y1, x2, y2, hex, w) {
    return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + w + '" ' + ink("stroke", hex) + "/>";
  }
  function sign(x, y, hex, plus) {
    return '<circle r="5.5" fill="none" stroke-width="1.4" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ' + ink("stroke", hex) + "/>" + stroke(x - 3, y, x + 3, y, hex, 1.4) +
      (plus ? stroke(x, y - 3, x, y + 3, hex, 1.4) : "");
  }
  function formula(f, cx, cy) {
    var ys = f.atoms.map(function (a) { return a[1]; }), mid = (Math.max.apply(null, ys) + Math.min.apply(null, ys)) / 2, out = [];
    var at = f.atoms.map(function (a) { return [cx + BOND * a[0], cy - BOND * (a[1] - mid)]; }), hub = [cx, cy + BOND * mid];
    f.bonds.forEach(function (b) {
      var p = at[b[0]], q = at[b[1]], d = [(q[0] - p[0]) / BOND, (q[1] - p[1]) / BOND], n = Math.hypot(d[0], d[1]), i, c;
      d = [d[0] / n, d[1] / n];
      function room(k) { var s = f.atoms[k][2]; return !s ? 0 : s.length > 1 && Math.abs(d[0]) > 0.5 ? 17 : 9; }
      p = [p[0] + d[0] * room(b[0]), p[1] + d[1] * room(b[0])];
      q = [q[0] - d[0] * room(b[1]), q[1] - d[1] * room(b[1])];
      if (b[2] === 2 && b[3] === 0) {
        for (i = -1; i < 2; i += 2) out.push('<line class="stick" style="stroke-width:1.7" x1="' + (p[0] - 2.2 * i * d[1]).toFixed(1) + '" y1="' + (p[1] + 2.2 * i * d[0]).toFixed(1) + '" x2="' +
          (q[0] - 2.2 * i * d[1]).toFixed(1) + '" y2="' + (q[1] + 2.2 * i * d[0]).toFixed(1) + '"/>');
        return;
      }
      out.push('<line class="stick" style="stroke-width:1.7;stroke-linecap:round" x1="' + p[0].toFixed(1) + '" y1="' + p[1].toFixed(1) + '" x2="' + q[0].toFixed(1) + '" y2="' + q[1].toFixed(1) + '"/>');
      if (b[2] === 2) {                                                        // the second line lies inside the ring
        c = [p, q].map(function (z) { return [z[0] + 0.2 * (hub[0] - z[0]), z[1] + 0.2 * (hub[1] - z[1])]; });
        out.push('<line class="stick" style="stroke-width:1.7" x1="' + c[0][0].toFixed(1) + '" y1="' + c[0][1].toFixed(1) + '" x2="' + c[1][0].toFixed(1) + '" y2="' + c[1][1].toFixed(1) + '"/>');
      }
    });
    f.atoms.forEach(function (a, k) {
      var p = at[k];
      if (a[2]) out.push(text("lab", p[0], p[1] + 5.5, a[2], "middle", ' style="font-size:16px;fill:' + (LETTER[a[2]] ? "color-mix(in srgb, " + LETTER[a[2]] + ' 78%, var(--ink, #1a1a1a))' : "var(--ink, #1a1a1a)") + '"'));
      if (a[3]) out.push(sign(p[0] + (a[2] ? 14 : 0), p[1] - (a[2] ? 10 : 12), RED, false));
      if (a[4]) out.push(sign(p[0] + 14, p[1] - 8, BLUE, true));
    });
    return out.join("");
  }
  function px(v) { return X0 + (X1 - X0) * v / 32; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var a = ACIDS[v.acid - 1]; return { water: a.water, dmso: a.dmso, loss: a.dmso - a.water, say: a.say }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", a = ACIDS[v.acid - 1], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x1 = px(m.water), x2 = px(m.dmso), mid = (x1 + x2) / 2;
      out.push(formula(a, 82, 98), text("lab", 82, 206, a.ion), text("num", 82, 223, (vi ? "từ " : "from ") + (vi ? a.vi : a.en)));
      [[Y1, BLUE, -1], [Y2, TEAL, 1]].forEach(function (r) {
        out.push(stroke(X0, r[0], X1, r[0], r[1], 1.6));
        for (k = 0; k <= 32; k += 4) out.push(stroke(px(k), r[0], px(k), r[0] + 5 * r[2], r[1], 1.2), text("num", px(k), r[0] + (r[2] < 0 ? -9 : 18), String(k)));
      });
      out.push(text("lab", X0 - 6, 30, vi ? "pKₐ trong nước" : "pKₐ in water", "start"), text("lab", X0 - 6, 212, vi ? "pKₐ trong DMSO" : "pKₐ in DMSO", "start"));
      out.push(stroke(x1, Y1, x2, Y2, RED, 2.6), '<circle r="5" cx="' + x1.toFixed(1) + '" cy="' + Y1 + '" ' + ink("fill", BLUE) + '/><circle r="5" cx="' + x2.toFixed(1) + '" cy="' + Y2 + '" ' +
        ink("fill", TEAL) + "/>");
      out.push(text("lab", x1 - 9, Y1 + 18, t.num(m.water, 1), "end"), text("lab", x2 + 9, Y2 - 8, t.num(m.dmso, 1), "start"));
      return out.join("");
    },
  };
})());
