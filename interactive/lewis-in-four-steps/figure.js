/* S14, chapter 4: the four steps of a Lewis structure. The reader sets lines and lone pairs, each atom shows its count, and the
   electrons that are left lie in a row below the drawing. */
chbFigure("lewis-in-four-steps", (function () {
  var W = 420, H = 270, K = 66, OUTER = { H: 1, C: 4, N: 5, O: 6, F: 7, Cl: 7 }, PAIR = "#0F6868", LONE = "#B45309", BAD = "#B3471B";
  /* the middle atom is first, y runs down; hydrogen fluoride has no middle, so both of its atoms are at the edge */
  var MOL = [
    { atoms: [["C", 0, 0], ["Cl", -1, 0], ["Cl", 0, 1], ["Cl", 1, 0], ["H", 0, -1]], order: [1, 2, 3, 4] },
    { atoms: [["C", 0, 0], ["H", -1, 0], ["H", 0, 1], ["H", 1, 0], ["H", 0, -1]], order: [1, 2, 3, 4] },
    { atoms: [["N", 0, 0], ["H", -1, 0], ["H", 0, 1], ["H", 1, 0]], order: [1, 2, 3] },
    { atoms: [["O", 0, -0.2], ["H", -0.8, 0.5], ["H", 0.8, 0.5]], order: [1, 2] },
    { atoms: [["H", -0.5, 0], ["F", 0.5, 0]], order: [1, 0] }
  ];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function room(s) { return s === "H" ? 2 : 8; }
  function build(v) {
    var m = MOL[v.molecule - 1], n = m.atoms.length - 1, lines = Math.min(v.lines, n), lone = m.atoms.map(function () { return 0; }), i, k, need = 0;
    var brought = m.atoms.reduce(function (s, a) { return s + OUTER[a[0]]; }, 0), heavy = m.order.filter(function (j) { return m.atoms[j][0] !== "H"; });
    heavy.forEach(function () { need += 3; });
    var left = v.outside, where = heavy.length ? heavy : m.order;
    where.forEach(function (j) { if (heavy.length) { k = Math.min(3, left); lone[j] += k; left -= k; } });
    for (i = 0; left > 0; i++, left--) lone[where[i % where.length]] += 1;
    lone[0] += v.middle;
    return { m: m, n: n, lines: lines, lone: lone, need: need, brought: brought };
  }
  function count(b, i) { return 2 * b.lone[i] + 2 * (i ? (i <= b.lines ? 1 : 0) : b.lines); }
  /* the free direction, a multiple of 45 degrees, that lies farthest from the ones in use */
  function free(used) {
    var best = 0, far = -1, k, d;
    for (k = 0; k < 8; k++) {
      d = used.reduce(function (m, u) { return Math.min(m, Math.abs(((k * 45 - u) % 360 + 540) % 360 - 180)); }, 360);
      if (d > far + 0.01) { far = d; best = k * 45; }
    }
    used.push(best);
    return best * Math.PI / 180;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = build(v), left = b.brought - 2 * (v.lines + v.outside + v.middle);
      return { brought: b.brought, left: left,
        say: left < 0 ? "over" : v.lines < b.n ? "join" : v.lines > b.n ? "extra" : v.outside < b.need ? "outside" : v.outside > b.need ? "crowded" : left > 0 ? "middle" : "done" };
    },
    draw: function (v, m, t) {
      var b = build(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, y, s;
      var at = b.m.atoms.map(function (a) { return [W / 2 + K * a[1], 104 + K * a[2]]; }), used = at.map(function () { return []; });
      for (i = 1; i <= b.n; i++) {
        var p = at[0], q = at[i], l = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / l, (q[1] - p[1]) / l], a = Math.atan2(u[1], u[0]) * 180 / Math.PI;
        used[0].push(a);
        used[i].push(a + 180);
        if (i <= b.lines) out += '<line stroke-width="2.4" ' + ink("stroke", PAIR) + ' x1="' + t.f2(p[0] + 15 * u[0]) + '" y1="' + t.f2(p[1] + 15 * u[1]) + '" x2="' + t.f2(q[0] - 15 * u[0]) + '" y2="' + t.f2(q[1] - 15 * u[1]) + '"/>';
      }
      b.m.atoms.forEach(function (a, i) {
        var p = at[i], n = count(b, i), k, w;
        out += '<text class="lab" style="font-size:18px" x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 6) + '" text-anchor="middle">' + a[0] + "</text>";
        for (k = 0; k < b.lone[i]; k++) {
          w = free(used[i]);
          [-3.6, 3.6].forEach(function (d) {
            out += '<circle r="2.5" ' + ink("fill", LONE) + ' cx="' + t.f2(p[0] + 17 * Math.cos(w) - d * Math.sin(w)) + '" cy="' + t.f2(p[1] + 17 * Math.sin(w) + d * Math.cos(w)) + '"/>';
          });
        }
        w = i ? Math.atan2(p[1] - at[0][1], p[0] - at[0][0]) + 0.5 : -Math.PI / 4;
        out += '<text class="num" x="' + t.f2(p[0] + 32 * Math.cos(w)) + '" y="' + t.f2(p[1] + 32 * Math.sin(w) + 4) + '" text-anchor="middle" ' + (n > room(a[0]) ? ink("fill", BAD) : "") + ">" + n + "</text>";
      });
      out += '<line class="tick" x1="20" x2="' + (W - 20) + '" y1="212" y2="212"/><text class="num" x="20" y="230">' + (t.lang === "vi" ? "còn trong tay" : "left in your hand") + "</text>";
      for (i = 0; i < Math.max(0, m.left); i++) {
        s = Math.floor(i / 2);
        x = 26 + 28 * s + 8 * (i % 2);
        y = 250;
        out += '<circle class="dot" r="3" cx="' + x + '" cy="' + y + '"/>';
      }
      return out;
    }
  };
})());
