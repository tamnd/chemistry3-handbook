/* O2, chapter 2: the seven steps from ethanal to its acetal with ethanol. Each state has its atoms as [number, symbol, charge, x, y] in units
   of one bond, its bonds as [atom, atom, order] and its arrows as [from, to], where one number is an atom and two numbers are a bond. They
   are those of mechanisms/ethanal-and-ethanol-in-acid.yaml. Atom 2 is the old carbon atom of C=O. */
chbFigure("acetal-steps", (function () {
  var STATES = [
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [3, "O", 0, 0.0, 1.0], [12, "H", 0, 0.7, 2.1], [11, "O", 1, 1.25, 2.95], [13, "H", 0,
        0.55, 3.65], [14, "C", 0, 2.2, 2.65], [15, "C", 0, 2.5, 1.7]],
      bonds: [[1, 2, 1], [2, 3, 2], [12, 11, 1], [11, 13, 1], [11, 14, 1], [14, 15, 1]], arrows: [[[3], [3, 12]], [[12, 11], [11]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [3, "O", 1, 0.0, 1.0], [12, "H", 0, -0.87, 1.5], [21, "O", 0, 1.75, -1.0], [22, "H", 0,
        1.75, -2.0], [23, "C", 0, 2.62, -0.5], [24, "C", 0, 3.1, 0.35]],
      bonds: [[1, 2, 1], [2, 3, 2], [3, 12, 1], [21, 22, 1], [21, 23, 1], [23, 24, 1]], arrows: [[[21], [21, 2]], [[2, 3], [3]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [3, "O", 0, 0.0, 1.0], [12, "H", 0, -0.87, 1.5], [21, "O", 1, 0.95, -0.5], [22, "H", 0,
        0.95, -1.5], [23, "C", 0, 1.82, 0.0], [24, "C", 0, 2.68, -0.5], [31, "O", 0, 0.95, -2.8], [32, "H", 0, 0.05, -3.2], [33, "C", 0, 1.85, -3.2],
        [34, "C", 0, 2.7, -2.7]],
      bonds: [[1, 2, 1], [2, 3, 1], [3, 12, 1], [2, 21, 1], [21, 22, 1], [21, 23, 1], [23, 24, 1], [31, 32, 1], [31, 33, 1], [33, 34, 1]], arrows:
        [[[31], [31, 22]], [[21, 22], [21]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [3, "O", 0, 0.0, 1.0], [12, "H", 0, -0.87, 1.5], [21, "O", 0, 0.87, -0.5], [23, "C", 0,
        1.73, 0.0], [24, "C", 0, 2.6, -0.5], [22, "H", 0, 0.7, 2.1], [31, "O", 1, 1.25, 2.95], [32, "H", 0, 0.55, 3.65], [33, "C", 0, 2.2, 2.65], [34,
        "C", 0, 2.5, 1.7]],
      bonds: [[1, 2, 1], [2, 3, 1], [3, 12, 1], [2, 21, 1], [21, 23, 1], [23, 24, 1], [22, 31, 1], [31, 32, 1], [31, 33, 1], [33, 34, 1]], arrows:
        [[[3], [3, 22]], [[22, 31], [31]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [3, "O", 1, 0.0, 1.0], [12, "H", 0, -0.87, 1.5], [22, "H", 0, 0.87, 1.5], [21, "O", 0,
        0.87, -0.5], [23, "C", 0, 1.73, 0.0], [24, "C", 0, 2.6, -0.5]],
      bonds: [[1, 2, 1], [2, 3, 1], [3, 12, 1], [3, 22, 1], [2, 21, 1], [21, 23, 1], [23, 24, 1]], arrows: [[[21], [2, 21]], [[2, 3], [3]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [21, "O", 1, 0.87, -0.5], [23, "C", 0, 1.73, 0.0], [24, "C", 0, 2.6, -0.5], [41, "O",
        0, 0.0, 2.1], [42, "H", 0, -0.87, 2.6], [43, "C", 0, 0.87, 2.6], [44, "C", 0, 1.73, 2.1]],
      bonds: [[1, 2, 1], [2, 21, 2], [21, 23, 1], [23, 24, 1], [41, 42, 1], [41, 43, 1], [43, 44, 1]], arrows: [[[41], [41, 2]], [[2, 21], [21]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [21, "O", 0, 0.87, -0.5], [23, "C", 0, 1.73, 0.0], [24, "C", 0, 2.6, -0.5], [41, "O",
        1, 0.0, 1.0], [42, "H", 0, -0.6, 1.8], [43, "C", 0, 0.95, 1.3], [44, "C", 0, 1.65, 2.0], [51, "O", 0, -0.6, 3.2], [52, "H", 0, -1.5, 3.5],
        [53, "C", 0, 0.3, 3.6], [54, "C", 0, 1.2, 3.2]],
      bonds: [[1, 2, 1], [2, 21, 1], [21, 23, 1], [23, 24, 1], [2, 41, 1], [41, 42, 1], [41, 43, 1], [43, 44, 1], [51, 52, 1], [51, 53, 1], [53, 54,
        1]], arrows: [[[51], [51, 42]], [[41, 42], [41]]] },
    { atoms: [[1, "C", 0, -0.87, -0.5], [2, "C", 0, 0.0, 0.0], [21, "O", 0, 0.87, -0.5], [23, "C", 0, 1.73, 0.0], [24, "C", 0, 2.6, -0.5], [41, "O",
        0, 0.0, 1.0], [43, "C", 0, 0.87, 1.5], [44, "C", 0, 1.73, 1.0], [42, "H", 0, -0.6, 2.3], [51, "O", 1, -0.1, 3.2], [52, "H", 0, -0.9, 3.8],
        [53, "C", 0, 0.9, 3.4], [54, "C", 0, 1.75, 2.9]],
      bonds: [[1, 2, 1], [2, 21, 1], [21, 23, 1], [23, 24, 1], [2, 41, 1], [41, 43, 1], [43, 44, 1], [42, 51, 1], [51, 52, 1], [51, 53, 1], [53, 54,
        1]], arrows: [] }
  ];
  var W = 420, H = 290, BOND = 46, TEAL = "#0F6B66", RED = "#B91C1C", LETTER = { 1: "A", 4: "L", 5: "A" }, SHADE = { A: "#1D4ED8", L: "#B45309" };
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function sum(list, f) { return list.reduce(function (s, x) { return s + f(x); }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STATES[v.step - 1], kind = {};
      s.atoms.forEach(function (a) { kind[a[0]] = a[1]; });
      return { charge: sum(s.atoms, function (a) { return a[2]; }), arrows: s.arrows.length, say: "s" + v.step,
        bonds: sum(s.bonds, function (b) { var o = b[0] === 2 ? b[1] : b[1] === 2 ? b[0] : 0; return o && kind[o] === "O" ? b[2] : 0; }) };
    },
    draw: function (v, m, t) {
      var s = STATES[v.step - 1], at = {}, seen = {}, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var xs = s.atoms.map(function (a) { return a[3]; }), ys = s.atoms.map(function (a) { return a[4]; });
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      s.atoms.forEach(function (a) { at[a[0]] = [W / 2 + BOND * (a[3] - mx), H / 2 + 6 - BOND * (a[4] - my)]; seen[a[0]] = a[1] !== "C"; });
      function toward(p, q, d) { var l = Math.hypot(q[0] - p[0], q[1] - p[1]); return [p[0] + d * (q[0] - p[0]) / l, p[1] + d * (q[1] - p[1]) / l]; }
      function mid(b) { return [(at[b[0]][0] + at[b[1]][0]) / 2, (at[b[0]][1] + at[b[1]][1]) / 2]; }
      function free(p) {                                   // on which side of the page is there more room at p?
        var c = [0, 0];
        s.atoms.forEach(function (a) { var q = at[a[0]], l = Math.hypot(q[0] - p[0], q[1] - p[1]) || 1; if (l < 2.2 * BOND) { c[0] -= (q[0] - p[0]) / (l * l); c[1] -= (q[1] - p[1]) / (l * l); } });
        return c;
      }
      s.bonds.forEach(function (b) {
        var p = seen[b[0]] ? toward(at[b[0]], at[b[1]], 11) : at[b[0]], q = seen[b[1]] ? toward(at[b[1]], at[b[0]], 11) : at[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
        var nx = -(q[1] - p[1]) / l, ny = (q[0] - p[0]) / l;
        (b[2] === 2 ? [-3, 3] : [0]).forEach(function (k) {
          out.push('<line class="line" style="stroke-width:1.8" x1="' + t.f2(p[0] + k * nx) + '" y1="' + t.f2(p[1] + k * ny) + '" x2="' + t.f2(q[0] + k * nx) + '" y2="' + t.f2(q[1] + k * ny) + '"/>');
        });
      });
      s.atoms.forEach(function (a) {
        var p = at[a[0]];
        if (a[1] !== "C") out.push('<text class="lab" text-anchor="middle" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 5) + '" ' + (a[1] === "O" ? ink("fill", RED, "font-size:15px") : 'style="font-size:15px"') + ">" + a[1] + "</text>");
        if (a[2]) out.push('<text class="lab" text-anchor="middle" x="' + t.f2(p[0] + 13) + '" y="' + t.f2(p[1] - 6) + '" ' + ink("fill", RED, "font-size:14px;font-weight:700") + ">+</text>");
      });
      out.push('<circle cx="' + t.f2(at[2][0]) + '" cy="' + t.f2(at[2][1]) + '" r="6" fill="none" stroke-width="1.6" ' + ink("stroke", TEAL) + "/>");
      s.arrows.forEach(function (r) {
        var pair = r[0].length === 1, goal, p, q, n, c, l, side;
        if (pair) {
          goal = r[1][0] === r[0][0] ? r[1][1] : r[1][0];
          var near = s.bonds.some(function (b) { return b.indexOf(goal) >= 0 && b.indexOf(r[0][0]) >= 0; });
          p = toward(at[r[0][0]], at[goal], 13); q = near ? mid(r[1]) : toward(at[goal], at[r[0][0]], 11);
        } else { p = mid(r[0]); q = at[r[1][0]]; }
        n = [-(q[1] - p[1]), q[0] - p[0]]; l = Math.hypot(n[0], n[1]) || 1; n = [n[0] / l, n[1] / l];
        c = free([(p[0] + q[0]) / 2, (p[1] + q[1]) / 2]);
        side = n[0] * c[0] + n[1] * c[1] < 0 ? -1 : 1;
        if (!pair || near) { p = [p[0] + 6 * side * n[0], p[1] + 6 * side * n[1]]; if (!pair) q = [q[0] + 13 * side * n[0], q[1] + 13 * side * n[1]]; else q = [q[0] + 6 * side * n[0], q[1] + 6 * side * n[1]]; }
        var bend = !pair || near ? 24 : 0.32 * l + 6, k = [(p[0] + q[0]) / 2 + bend * side * n[0], (p[1] + q[1]) / 2 + bend * side * n[1]];
        var u = Math.atan2(q[1] - k[1], q[0] - k[0]);
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " Q" + t.f2(k[0]) + " " + t.f2(k[1]) + " " + t.f2(q[0]) + " " + t.f2(q[1]) + '" fill="none" stroke-width="2" ' + ink("stroke", TEAL) + "/>",
          '<path d="M' + [0, 2.65, -2.65].map(function (e) { return e ? t.f2(q[0] + 8 * Math.cos(u + e)) + " " + t.f2(q[1] + 8 * Math.sin(u + e)) : t.f2(q[0]) + " " + t.f2(q[1]); }).join(" L") + ' Z" ' + ink("fill", TEAL) + "/>");
      });
      var move = LETTER[v.step - 1];
      if (move) out.push('<rect x="14" y="14" width="26" height="26" rx="4" fill="' + SHADE[move] + '"/>', '<text x="27" y="33" font-size="16" font-weight="700" text-anchor="middle" fill="#ffffff">' + move + "</text>");
      return out.join("");
    }
  };
})());
