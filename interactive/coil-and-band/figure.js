/* B1, chapter 10: a chain of glucose units with the axis along x, in angstroms. One unit is written down, and each next one is the same unit turned about
   the axis and moved along it. The places are those of figs/B1/_b1_10.py. The still picture is figs/B1/b1-10-coil-and-band.py. */
chbFigure("coil-and-band", (function () {
  var S = chbSpace, W = 440, H = 300, STICK = "#4B5563", OXYGEN = "#C81E1E", NAMES = "O4 C4 C3 C2 C1 O5 C5 C6 O6 O2 O3 O1".split(" ");
  var KINDS = [
    { turn: -60, step: 8 / 6, link: "#B45309", unit: [[-0.416, -2.034, -3.547], [-0.155, -3.402, -3.206], [1.329, -3.542, -2.87], [1.649, -4.869, -2.183], [0.709, -5.103, -0.986],
      [-0.64, -5.083, -1.436], [-1.028, -3.829, -2.016], [-2.506, -3.915, -2.427], [-3.144, -2.644, -2.369], [3.03, -4.861, -1.793],
      [2.083, -3.44, -4.091], [0.917, -4.089, -0.012]] },
    { turn: 180, step: 10.38 / 2, link: "#1D4ED8", unit: [[-2.377, -0.54, 0.765], [-1.138, -0.215, 0.126], [-0.622, 1.146, 0.589], [0.696, 1.464, -0.113], [1.667, 0.283, 0.035],
      [1.101, -0.949, -0.388], [-0.055, -1.274, 0.401], [-0.547, -2.688, 0.062], [-1.544, -3.117, 0.984], [1.239, 2.664, 0.46],
      [-1.592, 2.16, 0.288], [2.813, 0.54, -0.765]] }];
  var BONDS = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [1, 6], [5, 6], [6, 7], [7, 8], [3, 9], [2, 10], [4, 11]];
  function kind(v) { return KINDS[Math.round(v.link) - 1]; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var k = kind(v), along = Math.abs(Math.sin(v.turn * Math.PI / 180) * Math.cos(v.tilt * Math.PI / 180));
      return { length: v.units * k.step, turns: v.units * Math.abs(k.turn) / 360, say: (Math.round(v.link) === 1 ? "coil" : "band") + (along > 0.95 ? "end" : "") };
    },
    draw: function (v, m, t) {
      var k = kind(v), o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 160, scale: 6.6 }, f2 = t.f2, vi = t.lang === "vi", all = [], last = null, n = Math.round(v.units);
      function stick(p, q, colour) {
        var z = (p.z + q.z) / 2;
        all.push({ z: z, svg: '<line x1="' + f2(p.x) + '" y1="' + f2(p.y) + '" x2="' + f2(q.x) + '" y2="' + f2(q.y) + '" stroke-linecap="round" stroke="' + colour + '" stroke-width="2.6" stroke-opacity="' + f2(Math.max(0.35, Math.min(1, 0.72 + 0.06 * z))) + '"/>' });
      }
      function ball(p, r, colour) { all.push({ z: p.z + 0.2, svg: '<circle cx="' + f2(p.x) + '" cy="' + f2(p.y) + '" r="' + r + '" fill="' + colour + '"/>' }); }
      for (var i = 0; i < n; i++) {
        var a = i * k.turn * Math.PI / 180, x = (i - (n - 1) / 2) * k.step, end = i === n - 1;
        var at = k.unit.map(function (p) { return S.place([p[0] + x, p[1] * Math.cos(a) - p[2] * Math.sin(a), p[1] * Math.sin(a) + p[2] * Math.cos(a)], o, true); });
        BONDS.forEach(function (b) { if (end || NAMES[b[0]] !== "O1" && NAMES[b[1]] !== "O1") stick(at[b[0]], at[b[1]], STICK); });
        if (last) stick(last, at[0], k.link);
        at.forEach(function (p, j) { if (NAMES[j].charAt(0) === "O" && (end || NAMES[j] !== "O1")) ball(p, last && NAMES[j] === "O4" ? 3.6 : 2.4, last && NAMES[j] === "O4" ? k.link : OXYGEN); });
        last = at[4];
      }
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += '<circle cx="18" cy="17" r="4" fill="' + k.link + '"/><text class="lab" x="29" y="21">' + (vi ? "oxygen của liên kết " : "oxygen of the ") + (k.link === KINDS[0].link ? "α" : "β") + (vi ? "" : " link") + "</text>";
      out += '<circle cx="18" cy="37" r="3" fill="' + OXYGEN + '"/><text class="lab" x="29" y="41">' + (vi ? "oxygen khác" : "other oxygen") + "</text>";
      return out + '<line class="axis" x1="356" y1="17" x2="422" y2="17"/><line class="axis" x1="356" y1="13" x2="356" y2="21"/><line class="axis" x1="422" y1="13" x2="422" y2="21"/><text class="lab" x="389" y="36" text-anchor="middle">1 nm</text>';
    },
  };
})());
