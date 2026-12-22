/* F4, chapter 11: one centre with its four ranks, to turn. The groups of L-alanine and L-cysteine stand on the same places, as
   in figs/F4/f4-11-clockwise-r.py; the third model is the mirror image of the first. Unit vectors, z toward the reader. */
chbFigure("letter-reader", (function () {
  var S = chbSpace, W = 440, H = 236, A = Math.sqrt(2 / 3), B = Math.sqrt(1 / 3), BEHIND = 60;
  var RANK = ["#B45309", "#0F6868", "#1D4ED8", "#475569"], R = "#0F6868", LEFT = "#BE123C";
  var RIGHT = [A, B, 0], OTHER = [-A, B, 0], NEAR = [0, -B, A], FAR = [0, -B, -A];
  /* the groups in the order of their ranks, with their places */
  var MODELS = [
    { name: "L-alanine", groups: [["NH2", NEAR], ["COOH", RIGHT], ["CH3", OTHER], ["H", FAR]] },
    { name: "L-cysteine", groups: [["NH2", NEAR], ["CH2SH", OTHER], ["COOH", RIGHT], ["H", FAR]] },
    { name: "D-alanine", groups: [["NH2", NEAR], ["COOH", OTHER], ["CH3", RIGHT], ["H", FAR]] }];

  function look(v) { return MODELS[v.pick - 1].groups.map(function (g) { return S.view(g[1], v.turn, v.tilt); }); }
  /* does the way 1, 2, 3 go with the clock on the page? y goes up here */
  function clock(p) { return (p[1][0] - p[0][0]) * (p[2][1] - p[0][1]) - (p[1][1] - p[0][1]) * (p[2][0] - p[0][0]) < 0; }
  function small(s) { return s.replace(/(\d)/g, '<tspan dy="3" font-size="9">$1</tspan><tspan dy="-3">\u200b</tspan>'); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var p = look(v), off = Math.acos(Math.max(-1, Math.min(1, -p[3][2]))) * 180 / Math.PI, c = clock(p);
      return { angle: off, say: off <= BEHIND ? (c ? "back-r" : "back-s") : off >= 180 - BEHIND ? (c ? "front-s" : "front-r") : "side" };
    },
    draw: function (v, m, t) {
      var p = look(v), vi = t.lang === "vi", s = 72, o = [130, 115], all = [], model = MODELS[v.pick - 1], back = m.say.slice(0, 4) === "back";
      all.push({ z: 0, svg: '<circle class="atom" cx="' + o[0] + '" cy="' + o[1] + '" r="15" fill="#43474D"/><text x="' + o[0] + '" y="' + (o[1] + 4.5) + '" text-anchor="middle" font-size="13" fill="#FFFFFF">C</text>' });
      p.forEach(function (q, i) {
        var x = o[0] + s * q[0], y = o[1] - s * q[1];
        all.push({ z: q[2] / 2, svg: '<line stroke="currentColor" stroke-width="3" x1="' + t.f2(o[0] + 0.2 * s * q[0]) + '" y1="' + t.f2(o[1] - 0.2 * s * q[1]) + '" x2="' + t.f2(o[0] + 0.75 * s * q[0]) + '" y2="' + t.f2(o[1] - 0.75 * s * q[1]) + '"/>' });
        all.push({ z: q[2] + 0.001, svg: '<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(18 * (1 + 0.16 * q[2])) + '" fill="' + RANK[i] + '" class="atom"/><text x="' + t.f2(x) + '" y="' + t.f2(y + 5.5) +
          '" text-anchor="middle" font-size="16" font-weight="bold" fill="#FFFFFF">' + (i + 1) + "</text>" });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all), letter = m.say.slice(-1).toUpperCase(), sees = back ? letter : letter === "R" ? "S" : "R";
      if (m.say !== "side") {
        /* the way 1, 2, 3 on the page, round the middle of the three, outside the balls */
        var mid = [0, 1].map(function (k) { return (p[0][k] + p[1][k] + p[2][k]) / 3; }), sign = sees === "R" ? -1 : 1, r = 0;
        var ang = [0, 1, 2].map(function (i) { return Math.atan2(p[i][1] - mid[1], p[i][0] - mid[0]); });
        [0, 1, 2].forEach(function (i) { r = Math.max(r, Math.hypot(p[i][0] - mid[0], p[i][1] - mid[1])); });
        r = Math.min(s * r + 27, 100);
        var full = 2 * Math.PI, one = ((sign * (ang[1] - ang[0])) % full + full) % full, two = ((sign * (ang[2] - ang[1])) % full + full) % full, d = "", k, a;
        for (k = 0; k <= 60; k++) {
          a = ang[0] + sign * (one + two) * k / 60;
          d += (k ? "L" : "M") + t.f2(o[0] + s * mid[0] + r * Math.cos(a)) + " " + t.f2(o[1] - s * mid[1] - r * Math.sin(a));
        }
        var tip = [o[0] + s * mid[0] + r * Math.cos(a), o[1] - s * mid[1] - r * Math.sin(a)], u = [-sign * Math.sin(a), -sign * Math.cos(a)], col = back ? (letter === "R" ? R : LEFT) : "currentColor";
        out += '<path fill="none" stroke="' + col + '" stroke-width="2.4"' + (back ? "" : ' stroke-dasharray="6 4"') + ' d="' + d + '"/><path fill="' + col + '" d="M' + t.f2(tip[0] + 10 * u[0]) + " " + t.f2(tip[1] + 10 * u[1]) +
          "L" + t.f2(tip[0] - 5 * u[1]) + " " + t.f2(tip[1] + 5 * u[0]) + "L" + t.f2(tip[0] + 5 * u[1]) + " " + t.f2(tip[1] - 5 * u[0]) + 'Z"/>';
      }
      out += '<text class="lab" style="font-size:14px" x="286" y="28">' + model.name + "</text>";
      model.groups.forEach(function (g, i) {
        out += '<circle cx="295" cy="' + (50 + 24 * i) + '" r="9" fill="' + RANK[i] + '"/><text x="295" y="' + (54 + 24 * i) + '" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">' + (i + 1) +
          '</text><text class="lab" style="font-size:13px" x="312" y="' + (54.5 + 24 * i) + '">' + small(g[0]) + "</text>";
      });
      var known = m.say !== "side";
      return out + '<text x="286" y="' + (H - 40) + '" style="font-size:44px;font-style:italic;font-weight:bold" fill="' + (known ? (letter === "R" ? R : LEFT) : "currentColor") + '">' + (known ? letter : "?") +
        '</text><text class="num" style="font-size:11px" x="286" y="' + (H - 14) + '">' + (known ? (sees === "R" ? (vi ? "thuận chiều kim đồng hồ" : "you see: with the clock") : (vi ? "ngược chiều kim đồng hồ" : "you see: against the clock")) :
          (vi ? "chưa đọc được" : "do not read yet")) + "</text>";
    },
  };
})());
