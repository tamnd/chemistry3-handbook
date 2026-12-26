/* O2, chapter 8: a ring of six from two pieces, one picture at a time. Each state has the places of its atoms in units of one bond, its bonds as
   [atom, atom, order] and its arrows as [start x, start y, bend x, bend y, end x, end y]. The numbers 1 to 6 are those of the text, 7 to 10 are the
   rest of the old ring, 11 is the oxygen atom on C1 and 15 the one on C5, as in the three records mechanisms/ring-act-*.yaml. */
chbFigure("ring-act-slider", (function () {
  var GIVE = "#B45309", TAKE = "#1D4ED8", TEAL = "#0F6B66", RED = "#B91C1C", W = 420, H = 250, BOND = 54;
  var OLD = { 7: [-0.866, 1], 8: [-1.732, 0.5], 9: [-1.732, -0.5], 10: [-0.866, -1], 1: [0, -0.5], 2: [0, 0.5] };
  var CHAIN = [[1, 2, 1], [2, 7, 1], [7, 8, 1], [8, 9, 1], [9, 10, 1], [10, 1, 1]];
  var NEW = { 3: [0.866, 1], 4: [1.732, 0.5], 5: [1.732, -0.5], 15: [2.598, -1], 6: [0.866, -1] };
  var STATES = [
    { at: { 11: [0.75, -1.15], 3: [1.45, 1.55], 4: [2.316, 1.05], 5: [3.182, 1.55], 15: [3.182, 2.55], 6: [4.05, 1.05] }, minus: 11, act: 1,
      bonds: [[1, 2, 2], [1, 11, 1], [3, 4, 2], [4, 5, 1], [5, 15, 2], [5, 6, 1]],
      arrows: [[0.52, -1.3, 0.12, -1.3, 0.28, -0.9], [0.12, 0, 1.05, 0.25, 1.4, 1.38], [1.95, 1.42, 2.3, 1.95, 2.7, 1.42], [3.05, 2.05, 2.6, 2.1, 2.93, 2.47]] },
    { at: { 11: [0.75, -1.15], 3: [0.866, 1], 4: [1.732, 0.5], 5: [2.598, 1], 15: [2.598, 2], 6: [3.464, 0.5] }, minus: 15, act: 1,
      bonds: [[1, 11, 2], [2, 3, 1], [3, 4, 1], [4, 5, 2], [5, 15, 1], [5, 6, 1]], arrows: [] },
    { at: { 11: [0, -1.55], 3: [0.866, 1.05], 4: [1.85, 0.95], 5: [2.35, 0.05], 15: [3.35, 0.05], 6: [1.75, -0.85] }, minus: 15, act: 2,
      bonds: [[1, 11, 2], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 15, 1], [5, 6, 2]],
      arrows: [[3.3, -0.18, 3.1, -0.6, 2.85, -0.08], [1.93, -0.35, 1.1, 0.3, 0.14, -0.4], [-0.12, -1.02, -0.6, -1.1, -0.25, -1.46]] },
    { at: { 11: [0, -1.5], 3: NEW[3], 4: NEW[4], 5: NEW[5], 15: NEW[15], 6: NEW[6] }, minus: 11, act: 2,
      bonds: [[1, 11, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 15, 2], [5, 6, 1], [6, 1, 1]], arrows: [] },
    { at: { 11: [0, -1.5], 3: NEW[3], 4: NEW[4], 5: NEW[5], 15: NEW[15], 6: NEW[6] }, minus: 15, act: 3, hydroxy: 1,
      bonds: [[1, 11, 1], [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 15, 1], [5, 6, 2], [6, 1, 1]],
      arrows: [[2.62, -0.78, 2.6, -0.35, 2.24, -0.66], [1.24, -0.64, 0.85, -0.1, 0.48, -0.62], [-0.1, -1.0, -0.6, -1.05, -0.25, -1.42]] },
    { at: { 11: [0, -2.1], 3: NEW[3], 4: NEW[4], 5: NEW[5], 15: NEW[15], 6: NEW[6] }, minus: 11, act: 3, hydroxy: 1,
      bonds: [[2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 15, 2], [5, 6, 1], [6, 1, 2]], arrows: [] }
  ];
  STATES.forEach(function (s) {
    Object.keys(OLD).forEach(function (k) { s.at[k] = OLD[k]; });
    var twice = s.bonds[0][0] === 1 && s.bonds[0][1] === 2;
    s.bonds = CHAIN.slice(twice ? 1 : 0).concat(s.bonds);
  });
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function has(s, a, b) { return s.bonds.some(function (q) { return (q[0] === a && q[1] === b) || (q[0] === b && q[1] === a); }); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = STATES[v.step - 1], group = {}, parts = 0, names = Object.keys(s.at);
      names.forEach(function (k) { group[k] = k; });
      function root(k) { return group[k] === String(k) ? String(k) : root(group[k]); }
      s.bonds.forEach(function (b) { group[root(b[0])] = root(b[1]); });
      names.forEach(function (k) { if (root(k) === k) parts++; });
      return { rings: s.bonds.length - names.length + parts, joined: (has(s, 2, 3) ? 1 : 0) + (has(s, 1, 6) ? 1 : 0), arrows: s.arrows.length, say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var s = STATES[v.step - 1], at = {}, vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var all = Object.keys(s.at), xs = all.map(function (k) { return s.at[k][0]; }), ys = all.map(function (k) { return s.at[k][1]; });
      var mx = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, my = (Math.min.apply(null, ys) + Math.max.apply(null, ys)) / 2;
      function X(x) { return W / 2 + BOND * (x - mx); }
      function Y(y) { return H / 2 + 6 - BOND * (y - my); }
      all.forEach(function (k) { at[k] = [X(s.at[k][0]), Y(s.at[k][1])]; });
      function band(i, j, hex) {
        out.push('<line x1="' + t.f2(at[i][0]) + '" y1="' + t.f2(at[i][1]) + '" x2="' + t.f2(at[j][0]) + '" y2="' + t.f2(at[j][1]) + '" style="stroke:' + hex + ';stroke-opacity:0.25;stroke-width:18;stroke-linecap:round"/>');
      }
      function text(x, y, word, hex, size, anchor) {
        out.push('<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '" ' + (hex ? ink("fill", hex, "font-size:" + size + "px") : 'style="font-size:' + size + 'px"') + ">" + word + "</text>");
      }
      band(1, 2, GIVE); band(3, 4, TAKE); band(4, 5, TAKE); band(5, 6, TAKE);
      s.bonds.forEach(function (b) {
        var p = at[b[0]], q = at[b[1]], l = Math.hypot(q[0] - p[0], q[1] - p[1]), u = [(q[0] - p[0]) / l, (q[1] - p[1]) / l];
        if (b[1] > 10) q = [q[0] - 12 * u[0], q[1] - 12 * u[1]];
        var fresh = (b[0] === 2 && b[1] === 3) || (b[0] === 6 && b[1] === 1);
        (b[2] === 2 ? [-3, 3] : [0]).forEach(function (k) {
          out.push('<line class="line" style="stroke-width:' + (fresh ? (b[2] === 2 ? 3 : 4.5) : 1.8) + '" x1="' + t.f2(p[0] - k * u[1]) + '" y1="' + t.f2(p[1] + k * u[0]) + '" x2="' + t.f2(q[0] - k * u[1]) + '" y2="' + t.f2(q[1] + k * u[0]) + '"/>');
        });
      });
      [11, 15].forEach(function (k) {
        var p = at[k];
        text(p[0], p[1] + 5, "O", RED, 16);
        if (k === 11 && s.hydroxy) text(p[0] + 12, p[1] + 5, "H", "", 16);
        if (s.minus === k) text(p[0] + (k === 11 && s.hydroxy ? 25 : 14), p[1] - 5, "\u2212", TAKE, 16);
      });
      // Each number stands in the widest gap between the bonds of its atom.
      [1, 2, 3, 4, 5, 6].forEach(function (k) {
        var ways = s.bonds.filter(function (b) { return b[0] === k || b[1] === k; }).map(function (b) {
          var o = at[b[0] === k ? b[1] : b[0]];
          return Math.atan2(o[1] - at[k][1], o[0] - at[k][0]);
        }), best = -1, go = 0;
        for (var n = 0; n < 24; n++) {
          var a = n * Math.PI / 12, free = Math.min.apply(null, ways.map(function (w) { return Math.acos(Math.cos(a - w)); }));
          if (free > best + 1e-6) { best = free; go = a; }
        }
        text(at[k][0] + 18 * Math.cos(go), at[k][1] + 18 * Math.sin(go) + 4.5, String(k), k < 3 ? GIVE : TAKE, 13);
      });
      s.arrows.forEach(function (r) {
        var u = Math.atan2(Y(r[5]) - Y(r[3]), X(r[4]) - X(r[2])), x = X(r[4]), y = Y(r[5]);
        out.push('<path d="M' + [X(r[0]), Y(r[1])].map(t.f2).join(" ") + " Q" + [X(r[2]), Y(r[3]), x, y].map(t.f2).join(" ") + '" fill="none" stroke-width="1.8" ' + ink("stroke", TEAL) + "/>",
          '<path d="M' + t.f2(x) + " " + t.f2(y) + [2.65, -2.65].map(function (e) { return " L" + t.f2(x + 8 * Math.cos(u + e)) + " " + t.f2(y + 8 * Math.sin(u + e)); }).join("") + ' Z" ' + ink("fill", TEAL) + "/>");
      });
      text(12, 20, (vi ? ["Màn một: nối", "Màn hai: khép vòng", "Màn ba: nước rời đi"] : ["First act: the join", "Second act: the ring", "Third act: water"])[s.act - 1], "", 14, "start");
      return out.join("");
    },
  };
})());
