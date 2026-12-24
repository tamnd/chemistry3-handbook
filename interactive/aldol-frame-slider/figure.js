/* O2, chapter 7: the aldol of ethanal in base, one state at a time. Each state has its atoms as [number, symbol, charge, x, y] in units of one
   bond, its bonds as [atom, atom, order] and its arrows as [start x, start y, bend x, bend y, end x, end y]. The atoms, the bonds and the meaning
   of the arrows are those of mechanisms/two-ethanal-aldol-in-base.yaml. Atoms 4 and 5 are the giver, atoms 8 and 9 the taker. */
chbFigure("aldol-frame-slider", (function () {
  var GIVE = "#B45309", TAKE = "#1D4ED8", TEAL = "#0F6B66", RED = "#B91C1C", W = 420, H = 230, BOND = 62;
  var STATES = [
    { atoms: [[2, "H", 0, -3.5, 1.1], [1, "O", -1, -2.75, 0.6], [3, "H", 0, -1.732, 0], [4, "C", 0, -0.866, -0.5], [5, "C", 0, 0, 0], [6, "O", 0, 0, 1]],
      bonds: [[2, 1, 1], [3, 4, 1], [4, 5, 1], [5, 6, 2]],
      arrows: [[-2.7, 0.38, -2.5, -0.1, -1.93, -0.06], [-1.27, -0.15, -0.87, 0.5, -0.47, -0.12], [0.1, 0.5, 0.6, 0.55, 0.23, 0.93]] },
    { atoms: [[8, "C", 0, -3.7, -0.5], [9, "C", 0, -2.834, 0], [10, "O", 0, -2.834, 1], [4, "C", 0, -0.866, -0.5], [5, "C", 0, 0, 0], [6, "O", -1, 0, 1]],
      bonds: [[8, 9, 1], [9, 10, 2], [4, 5, 2], [5, 6, 1]],
      arrows: [[0.2, 0.92, 0.6, 0.6, 0.1, 0.48], [-0.47, -0.12, -1.5, 0.95, -2.68, 0.07], [-2.93, 0.5, -3.44, 0.55, -3.06, 0.93]] },
    { atoms: [[8, "C", 0, -2.598, -0.5], [9, "C", 0, -1.732, 0], [10, "O", -1, -1.732, 1], [4, "C", 0, -0.866, -0.5], [5, "C", 0, 0, 0], [6, "O", 0, 0, 1],
        [12, "H", 0, -2.9, 1.35], [13, "O", 0, -3.8, 1], [14, "H", 0, -4.5, 1.6]],
      bonds: [[8, 9, 1], [9, 10, 1], [9, 4, 1], [4, 5, 1], [5, 6, 2], [12, 13, 1], [13, 14, 1]],
      arrows: [[-1.92, 1.12, -2.3, 1.62, -2.72, 1.43], [-3.33, 1.06, -3.3, 0.62, -3.64, 0.8]] },
    { atoms: [[8, "C", 0, -2.598, -0.5], [9, "C", 0, -1.732, 0], [10, "O", 0, -1.732, 1], [12, "H", 0, -0.95, 1.45], [4, "C", 0, -0.866, -0.5], [5, "C", 0, 0, 0],
        [6, "O", 0, 0, 1], [13, "O", -1, -3.7, 1], [14, "H", 0, -4.4, 1.6]],
      bonds: [[8, 9, 1], [9, 10, 1], [10, 12, 1], [9, 4, 1], [4, 5, 1], [5, 6, 2], [13, 14, 1]], arrows: [] }
  ];
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STATES[v.step - 1], chain = { 4: 1 }, more = true;
      var carbon = s.atoms.filter(function (a) { return a[1] === "C"; }).map(function (a) { return a[0]; });
      while (more) {                                       // walk along C-C bonds from the alpha carbon of the giver
        more = false;
        s.bonds.forEach(function (b) {
          if (carbon.indexOf(b[0]) < 0 || carbon.indexOf(b[1]) < 0 || !!chain[b[0]] === !!chain[b[1]]) return;
          chain[b[0]] = chain[b[1]] = 1; more = true;
        });
      }
      return { charge: s.atoms.reduce(function (n, a) { return n + a[2]; }, 0), chain: Object.keys(chain).length, arrows: s.arrows.length, say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var s = STATES[v.step - 1], at = {}, mark = {}, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xs = s.atoms.map(function (a) { return a[3]; }), ys = s.atoms.map(function (a) { return a[4]; });
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      function X(x) { return W / 2 + BOND * (x - mx); }
      function Y(y) { return H / 2 - 4 - BOND * (y - my); }
      s.atoms.forEach(function (a) { at[a[0]] = [X(a[3]), Y(a[4])]; mark[a[0]] = a[1]; });
      function band(i, j, hex) {
        out.push('<line x1="' + t.f2(at[i][0]) + '" y1="' + t.f2(at[i][1]) + '" x2="' + t.f2(at[j][0]) + '" y2="' + t.f2(at[j][1]) + '" style="stroke:' + hex + ';stroke-opacity:0.33;stroke-width:21;stroke-linecap:round"/>');
      }
      function text(x, y, word, hex, size) {
        out.push('<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (hex ? ink("fill", hex, "font-size:" + size + "px") : 'style="font-size:' + size + 'px"') + ">" + word + "</text>");
      }
      band(4, 5, GIVE);
      if (at[8]) band(8, 9, TAKE);
      s.bonds.forEach(function (b) {
        var p = at[b[0]], q = at[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / l, (q[1] - p[1]) / l];
        if (mark[b[0]] !== "C") p = [p[0] + 12 * u[0], p[1] + 12 * u[1]];
        if (mark[b[1]] !== "C") q = [q[0] - 12 * u[0], q[1] - 12 * u[1]];
        (b[2] === 2 ? [-3, 3] : [0]).forEach(function (k) {
          out.push('<line class="line" style="stroke-width:' + (b[0] === 9 && b[1] === 4 ? 4.5 : 1.8) + '" x1="' + t.f2(p[0] - k * u[1]) + '" y1="' + t.f2(p[1] + k * u[0]) + '" x2="' + t.f2(q[0] - k * u[1]) + '" y2="' + t.f2(q[1] + k * u[0]) + '"/>');
        });
      });
      s.atoms.forEach(function (a) {
        var p = at[a[0]];
        if (a[1] !== "C") text(p[0], p[1] + 5, a[1], a[1] === "O" ? RED : "", 16);
        if (a[2]) text(p[0] + 14, p[1] - 5, "\u2212", TAKE, 16);
      });
      s.arrows.forEach(function (r) {
        var u = Math.atan2(Y(r[5]) - Y(r[3]), X(r[4]) - X(r[2])), x = X(r[4]), y = Y(r[5]);
        out.push('<path d="M' + [X(r[0]), Y(r[1])].map(t.f2).join(" ") + " Q" + [X(r[2]), Y(r[3]), x, y].map(t.f2).join(" ") + '" fill="none" stroke-width="2" ' + ink("stroke", TEAL) + "/>",
          '<path d="M' + t.f2(x) + " " + t.f2(y) + [2.65, -2.65].map(function (e) { return " L" + t.f2(x + 9 * Math.cos(u + e)) + " " + t.f2(y + 9 * Math.sin(u + e)); }).join("") + ' Z" ' + ink("fill", TEAL) + "/>");
      });
      text((at[4][0] + at[5][0]) / 2 + 22, Math.max(at[4][1], at[5][1]) + 25, vi ? "phân tử cho" : "giver", GIVE, 14);
      if (at[8]) text((at[8][0] + at[9][0]) / 2, Math.max(at[8][1], at[9][1]) + 25, vi ? "phân tử nhận" : "taker", TAKE, 14);
      return out.join("");
    },
  };
})());
