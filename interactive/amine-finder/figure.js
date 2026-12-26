/* O2, chapter 12: six molecules and the pairs of their nitrogen atoms. The places are those of the records in structures/. See figure.yaml. */
chbFigure("amine-finder", (function () {

  var W = 460, H = 280, INK = { free: "#86198F", plane: "#1D4ED8", cloud: "#0F6868", lent: "#BE123C" };
  // An atom: its letters ("" for carbon in the chain), x, y, and for hydrogen the number and the side. A bond: two atoms, and for a double bond the middle of its ring or 0.
  var M = [
    { name: "caffeine", size: 42.5,
      nitrogen: [[1, "cloud"], [3, "plane"], [8, "lent"], [12, "lent"]],
      atoms: [["", 1.79, -1.76], ["N", 1.48, -0.81], ["", 2.07, 0.0], ["N", 1.48, 0.81], ["", 0.53, 0.5], ["", 0.53, -0.5], ["", -0.34, -1.0], ["O", -0.34, -2.0], ["N", -1.2, -0.5], ["", -2.07, -1.0], ["", -1.2, 0.5], ["O", -2.07, 1.0], ["N", -0.34, 1.0], ["", -0.34, 2.0]],
      bonds: [[0, 1], [1, 2], [2, 3, [1.22, 0.0]], [3, 4], [4, 5, [1.22, 0.0]], [5, 1], [5, 6], [6, 7, 0], [6, 8], [8, 9], [8, 10], [10, 11, 0], [10, 12], [12, 4], [12, 13]] },
    { name: "histamine", size: 46,
      nitrogen: [[0, "free"], [5, "cloud"], [7, "plane"]],
      atoms: [["N", -2.02, 0.84, 2, -1], ["", -1.02, 0.84], ["", -0.52, -0.03], ["", 0.48, -0.03], ["", 1.07, -0.84], ["N", 2.02, -0.53, 1, 1], ["", 2.02, 0.47], ["N", 1.07, 0.78]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4, [1.33, -0.03]], [4, 5], [5, 6], [6, 7, [1.33, -0.03]], [7, 3]] },
    { name: "paracetamol", size: 46,
      nitrogen: [[3, "lent"]],
      atoms: [["", -2.6, -1.0], ["", -1.73, -0.5], ["O", -1.73, 0.5], ["N", -0.87, -1.0, 1, -2], ["", -0.0, -0.5], ["", 0.87, -1.0], ["", 1.73, -0.5], ["", 1.73, 0.5], ["O", 2.6, 1.0, 1, 1], ["", 0.87, 1.0], ["", -0.0, 0.5]],
      bonds: [[0, 1], [1, 2, 0], [1, 3], [3, 4], [4, 5, [0.87, 0.0]], [5, 6], [6, 7, [0.87, 0.0]], [7, 8], [7, 9], [9, 10, [0.87, 0.0]], [10, 4]] },
    { name: "quinine", size: 34.0,
      nitrogen: [[6, "plane"], [16, "free"]],
      atoms: [["", 2.17, -2.5], ["O", 3.03, -2.0], ["", 3.03, -1.0], ["", 3.9, -0.5], ["", 3.9, 0.5], ["", 3.03, 1.0], ["N", 3.03, 2.0], ["", 2.17, 2.5], ["", 1.3, 2.0], ["", 1.3, 1.0], ["", 0.43, 0.5], ["", -0.43, 1.0], ["", -0.43, 2.0], ["", -1.3, 2.5], ["", -1.01, 1.78], ["", -1.59, 1.22], ["N", -1.3, 0.5], ["", -2.17, 1.0], ["", -2.17, 2.0], ["", -3.03, 2.5], ["", -3.9, 2.0], ["O", 0.43, -0.5, 1, 1], ["", 2.17, 0.5], ["", 2.17, -0.5]],
      bonds: [[0, 1], [1, 2], [2, 3, [3.03, -0.0]], [3, 4], [4, 5, [3.03, -0.0]], [5, 6], [6, 7, [2.17, 1.5]], [7, 8], [8, 9, [2.17, 1.5]], [9, 10], [10, 11], [11, 12], [12, 13], [13, 14], [14, 15], [15, 16], [16, 11], [16, 17], [17, 18], [18, 13], [18, 19], [19, 20, 0], [10, 21], [9, 22], [22, 5], [22, 23, [3.03, -0.0]], [23, 2]] },
    { name: "lidocaine", size: 46,
      nitrogen: [[2, "free"], [8, "lent"]],
      atoms: [["", -3.46, 0.0], ["", -2.6, -0.5], ["N", -1.73, 0.0], ["", -1.73, 1.0], ["", -2.6, 1.5], ["", -0.87, -0.5], ["", -0.0, 0.0], ["O", -0.0, 1.0], ["N", 0.87, -0.5, 1, -2], ["", 1.73, 0.0], ["", 2.6, -0.5], ["", 2.6, -1.5], ["", 3.46, 0.0], ["", 3.46, 1.0], ["", 2.6, 1.5], ["", 1.73, 1.0], ["", 0.87, 1.5]],
      bonds: [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6], [6, 7, 0], [6, 8], [8, 9], [9, 10, [2.6, 0.5]], [10, 11], [10, 12], [12, 13, [2.6, 0.5]], [13, 14], [14, 15, [2.6, 0.5]], [15, 9], [15, 16]] },
    { name: "adenine", size: 46,
      nitrogen: [[0, "cloud"], [2, "plane"], [4, "plane"], [6, "cloud"], [8, "plane"]],
      atoms: [["N", -0.77, 1.5, 2, 1], ["", -0.77, 0.5], ["N", -1.64, -0.0], ["", -1.64, -1.0], ["N", -0.77, -1.5], ["", 0.1, -1.0], ["N", 1.05, -1.31, 1, 1], ["", 1.64, -0.5], ["N", 1.05, 0.31], ["", 0.1, -0.0]],
      bonds: [[0, 1], [1, 2, [-0.77, -0.5]], [2, 3], [3, 4, [-0.77, -0.5]], [4, 5], [5, 6], [6, 7], [7, 8, [0.78, -0.5]], [8, 9], [9, 1], [9, 5, [0.78, -0.5]]] }
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function one(v) { return M[Math.round(v.mol) - 1]; }
  function which(v) { return Math.min(Math.round(v.atom), one(v).nitrogen.length); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { count: one(v).nitrogen.length, shown: which(v), say: one(v).nitrogen[which(v) - 1][1] }; },
    draw: function (v, m, t) {
      var o = one(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function at(i) { return [W / 2 + o.size * o.atoms[i][1], 128 - o.size * o.atoms[i][2]]; }
      o.nitrogen.forEach(function (n, k) {
        var p = at(n[0]), on = k + 1 === m.shown, hex = on ? INK[n[1]] : "#64748B";
        out.push('<circle cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="' + (on ? 15 : 12) + '" stroke-width="' + (on ? 3 : 1) + '" fill="' + hex + '" fill-opacity="' + (on ? 0.25 : 0.12) + '" ' + ink("stroke", hex) + "/>");
      });
      o.bonds.forEach(function (b) {
        var p = at(b[0]), q = at(b[1]), n = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / n, (q[1] - p[1]) / n], s, c, k;
        if (o.atoms[b[0]][0]) p = [p[0] + 9 * u[0], p[1] + 9 * u[1]];
        if (o.atoms[b[1]][0]) q = [q[0] - 9 * u[0], q[1] - 9 * u[1]];
        function shifted(d, cut) { return bar(p[0] - d * u[1] + cut * u[0], p[1] + d * u[0] + cut * u[1], q[0] - d * u[1] - cut * u[0], q[1] + d * u[0] - cut * u[1], "#111827", 1.7); }
        if (b.length === 2) out.push(shifted(0, 0));
        else if (!b[2]) out.push(shifted(2, 0), shifted(-2, 0));
        else {
          c = [W / 2 + o.size * b[2][0], 128 - o.size * b[2][1]];
          s = (c[1] - p[1]) * u[0] - (c[0] - p[0]) * u[1] > 0 ? 4 : -4;
          k = 0.1 * n;
          out.push(shifted(0, 0), shifted(s, k));
        }
      });
      o.atoms.forEach(function (a, i) {
        var p = at(i), h;
        if (!a[0]) return;
        out.push(text("symbol", p[0], p[1] + 4.6, a[0], "middle", ' font-size="13" fill="currentColor"'));
        if (!a[3]) return;
        h = "H" + (a[3] > 1 ? '<tspan font-size="9" dy="3">' + a[3] + "</tspan>" : "");
        out.push(text("symbol", p[0] + (a[4] === 1 ? 5 : a[4] === -1 ? -5 : 0), p[1] + 4.6 + (a[4] === 2 ? -13 : a[4] === -2 ? 13 : 0), h, a[4] === 1 ? "start" : a[4] === -1 ? "end" : "middle", ' font-size="13" fill="currentColor"'));
      });
      out.push(text("lab", W / 2, H - 14, o.name));
      return out.join("");
    },
  };
})());
