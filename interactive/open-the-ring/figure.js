/* M1, chapter 12: one ring of lactide opens at the end of a chain. Each state has the places of its atoms in units of one bond, its bonds as
   [atom, atom, order], where the order 0 is a dashed contact, and its arrows as [from, to], where one number is an atom and two numbers are a
   bond. The places are those of figs/M1/m1-12-open-the-ring.py. Atom 1 is the carbon atom that is attacked, 2 the oxygen atom of the ring that
   leaves it, 8 the oxygen atom at the end of the chain, 12 the metal and 13 the rest of the chain. */
chbFigure("open-the-ring", (function () {
  var H = Math.sqrt(3) / 2, W = 420, HIGH = 240, BOND = 43, TEAL = "#0F6B66", RED = "#B91C1C", OLD = "#1D4ED8", NEW = "#B45309";
  var HEX = { 1: [-H, 0.5], 2: [-H, -0.5], 3: [0, -1], 4: [H, -0.5], 5: [H, 0.5], 6: [0, 1], 7: [-2 * H, 1], 9: [0, -2], 10: [2 * H, -1], 11: [0, 2] };
  var RING = [[2, 3, 1], [3, 9, 1], [3, 4, 1], [4, 10, 2], [4, 5, 1], [5, 6, 1], [6, 11, 1], [6, 1, 1], [8, 12, 1], [8, 13, 1]];
  function put(more) { var k, out = {}; for (k in HEX) out[k] = HEX[k]; for (k in more) out[k] = more[k]; return out; }
  var HELD = put({ 8: [-2.55, -0.75], 12: [-3, 0.2], 13: [-3.35, -1.35] });
  var FOUR = put({ 7: [-1.21, 1.44], 8: [-1.85, 0.33], 12: [-2.19, 1.27], 13: [-2.55, -0.4] });
  var LONG = { 7: [2 * H, -1], 11: [3 * H, 1.5], 10: [5 * H, 1.5], 9: [6 * H, -1] };
  [13, 8, 1, 6, 5, 4, 3, 2, 12].forEach(function (k, n) { LONG[k] = [H * n, n % 2 ? 0.5 : 0]; });
  var STATES = [
    { at: HELD, bonds: RING.concat([[1, 2, 1], [1, 7, 2], [12, 7, 0]]), arrows: [] },
    { at: HELD, bonds: RING.concat([[1, 2, 1], [1, 7, 2], [12, 7, 0]]), arrows: [[[8], [8, 1]], [[1, 7], [7]]] },
    { at: FOUR, bonds: RING.filter(function (b) { return b[1] !== 12; }).concat([[1, 2, 1], [1, 7, 1], [1, 8, 1], [7, 12, 1], [12, 8, 0]]), arrows: [[[7], [1, 7]], [[1, 2], [2]]] },
    { at: LONG, bonds: RING.filter(function (b) { return b[1] !== 12; }).concat([[1, 7, 2], [1, 8, 1], [2, 12, 1]]), arrows: [] }
  ];
  var LETTER = { 2: "O", 5: "O", 7: "O", 8: "O", 10: "O", 12: "M", 13: "R" };
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }

  return {
    view: "0 0 " + W + " " + HIGH,
    model: function (v) {
      var b = STATES[v.step - 1].bonds, near = b.filter(function (x) { return x[2] && (x[0] === 1 || x[1] === 1); });
      return { ring: near.some(function (x) { return x[1] === 2; }) ? 6 : 0, partners: near.length, say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var s = STATES[v.step - 1], at = {}, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + HIGH + '"/>'];
      var xs = [], ys = [];
      for (k in s.at) { xs.push(s.at[k][0]); ys.push(s.at[k][1]); }
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      for (k in s.at) at[k] = [W / 2 + BOND * (s.at[k][0] - mx), HIGH / 2 - BOND * (s.at[k][1] - my)];
      function toward(p, q, d) { var l = Math.hypot(q[0] - p[0], q[1] - p[1]); return [p[0] + d * (q[0] - p[0]) / l, p[1] + d * (q[1] - p[1]) / l]; }
      function mid(b) { return [(at[b[0]][0] + at[b[1]][0]) / 2, (at[b[0]][1] + at[b[1]][1]) / 2]; }
      [[8, OLD], [2, NEW]].forEach(function (x) { out.push('<circle cx="' + t.f2(at[x[0]][0]) + '" cy="' + t.f2(at[x[0]][1]) + '" r="15" fill="' + x[1] + '" opacity="0.25"/>'); });
      s.bonds.forEach(function (b) {
        var p = LETTER[b[0]] ? toward(at[b[0]], at[b[1]], 11) : at[b[0]], q = LETTER[b[1]] ? toward(at[b[1]], at[b[0]], 11) : at[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]);
        var nx = -(q[1] - p[1]) / l, ny = (q[0] - p[0]) / l;
        (b[2] === 2 ? [-3, 3] : [0]).forEach(function (d) {
          out.push('<line class="line" style="stroke-width:1.8' + (b[2] ? "" : ";stroke-dasharray:4 4") + '" x1="' + t.f2(p[0] + d * nx) + '" y1="' + t.f2(p[1] + d * ny) + '" x2="' + t.f2(q[0] + d * nx) + '" y2="' + t.f2(q[1] + d * ny) + '"/>');
        });
      });
      for (k in LETTER) out.push('<text class="lab" text-anchor="middle" x="' + t.f2(at[k][0]) + '" y="' + t.f2(at[k][1] + 5) + '" ' + (LETTER[k] === "O" ? ink("fill", RED, "font-size:15px") : 'style="font-size:15px' + (LETTER[k] === "M" ? ";font-weight:700" : "") + '"') + ">" + LETTER[k] + "</text>");
      out.push('<circle cx="' + t.f2(at[1][0]) + '" cy="' + t.f2(at[1][1]) + '" r="6" fill="none" stroke-width="1.6" ' + ink("stroke", TEAL) + "/>");
      var centre = [0, 0];
      [1, 2, 3, 4, 5, 6].forEach(function (i) { centre[0] += at[i][0] / 6; centre[1] += at[i][1] / 6; });
      s.arrows.forEach(function (r) {
        var pair = r[0].length === 1, near = false, p, q, n, l, side;
        if (pair) {
          var goal = r[1][0] === r[0][0] ? r[1][1] : r[1][0], from = r[0][0];
          near = s.bonds.some(function (b) { var e = b.slice(0, 2); return b[2] && e.indexOf(goal) >= 0 && e.indexOf(from) >= 0; });
          p = near ? at[from] : toward(at[from], at[goal], 13); q = near ? mid(r[1]) : toward(at[goal], at[from], 9);
        } else { p = mid(r[0]); q = at[r[1][0]]; }
        n = [-(q[1] - p[1]), q[0] - p[0]]; l = Math.hypot(n[0], n[1]) || 1; n = [n[0] / l, n[1] / l];
        side = n[0] * (p[0] - centre[0]) + n[1] * (p[1] - centre[1]) < 0 ? -1 : 1;                   // the arrow bends away from the ring
        if (pair && near) side = -1;
        if (!pair || near) { p = [p[0] + (pair ? 13 : 6) * side * n[0], p[1] + (pair ? 13 : 6) * side * n[1]]; q = [q[0] + (pair ? 5 : 15) * side * n[0], q[1] + (pair ? 5 : 15) * side * n[1]]; }
        var bend = !pair || near ? 18 : -0.25 * l, c = [(p[0] + q[0]) / 2 + bend * side * n[0], (p[1] + q[1]) / 2 + bend * side * n[1]], u = Math.atan2(q[1] - c[1], q[0] - c[0]);
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + " Q" + t.f2(c[0]) + " " + t.f2(c[1]) + " " + t.f2(q[0]) + " " + t.f2(q[1]) + '" fill="none" stroke-width="2" ' + ink("stroke", TEAL) + "/>",
          '<path d="M' + [0, 2.65, -2.65].map(function (e) { return e ? t.f2(q[0] + 8 * Math.cos(u + e)) + " " + t.f2(q[1] + 8 * Math.sin(u + e)) : t.f2(q[0]) + " " + t.f2(q[1]); }).join(" L") + ' Z" ' + ink("fill", TEAL) + "/>");
      });
      return out.join("");
    }
  };
})());
