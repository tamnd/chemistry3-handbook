/* O2, chapter 12: a nitrogen atom with three groups that turns inside out like an umbrella. See figure.yaml. */
chbFigure("umbrella-turn", (function () {
  var S = chbSpace, W = 460, H = 280, SCALE = 62, LONG = 1.45, UP = 0.45, HILL = 29.3, VIOLET = "#86198F", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function bar(x1, y1, x2, y2, hex, w, extra) { return line("", x1, y1, x2, y2, ' stroke-width="' + w + '" ' + ink("stroke", hex) + (extra || "")); }
  function hill(h) { return HILL * Math.pow(1 - h * h, 2); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { hill: hill(v.h), say: Math.abs(v.h) < 0.05 ? "flat" : v.h > 0.95 ? "up" : v.h < -0.95 ? "down" : "way" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 142, cy: 142, scale: SCALE }, y = UP * v.h, r = Math.sqrt(LONG * LONG - y * y), n = [0, y / 2, 0], pieces = [], path = [], k;
      function ball(p, size, c, letter) {
        var q = S.place(p, o), z = SCALE * size * q.f;
        pieces.push({ z: q.z, svg: '<circle class="atom" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(z) + '" fill="' + c[0] + '"/><text class="symbol" x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 0.36 * z) + '" font-size="' + t.f2(z) +
          '" fill="' + c[1] + '" text-anchor="middle">' + letter + "</text>" });
      }
      function pair(side, part) {                                           // a round body for the part of the pair on one side
        if (part < 0.04) return;
        var q = S.place([0, n[1] + side * (0.36 + 0.42 * part), 0], o), e = S.view([0, side, 0], v.turn, v.tilt), l = Math.hypot(e[0], e[1]), a = 0.24 + 0.26 * part, b = 0.17 + 0.12 * part;
        pieces.push({ z: q.z, svg: '<ellipse fill-opacity="0.35" fill="' + VIOLET + '" stroke-width="1.6" ' + ink("stroke", VIOLET) + ' rx="' + t.f2(SCALE * b * q.f) + '" ry="' + t.f2(SCALE * q.f * Math.sqrt(a * a * l * l + b * b * (1 - l * l))) +
          '" transform="translate(' + t.f2(q.x) + " " + t.f2(q.y) + ") rotate(" + t.f2(l > 1e-9 ? Math.atan2(e[0], e[1]) * 180 / Math.PI : 0) + ')"/>' });
      }
      function px(h) { return 372 + 62 * h; }
      function py(e) { return 200 - 4 * e; }
      for (k = 0; k < 3; k++) {
        var a = Math.PI * (0.5 + 2 * k / 3), g = [r * Math.cos(a), -y / 2, r * Math.sin(a)], p = S.place([n[0] + 0.2 * (g[0] - n[0]), n[1] + 0.2 * (g[1] - n[1]), n[2] + 0.2 * (g[2] - n[2])], o), q = S.place(g, o);
        pieces.push({ z: (p.z + q.z) / 2, svg: '<line class="stick" style="stroke-width:' + t.f2(6 * q.f) + ';stroke-linecap:round" x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' });
        ball(g, 0.3, S.COLOURS.C, "C");
      }
      ball(n, 0.3, S.COLOURS.N, "N");
      pair(1, (1 + v.h) / 2);
      pair(-1, (1 - v.h) / 2);
      for (k = -110; k <= 110; k += 4) path.push(t.f2(px(k / 100)) + "," + t.f2(py(hill(k / 100))));
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + line("axis", 300, 206, 446, 206) +
        '<polyline fill="none" stroke-width="2.2" ' + ink("stroke", BROWN) + ' points="' + path.join(" ") + '"/><circle r="6" cx="' + t.f2(px(v.h)) + '" cy="' + t.f2(py(m.hill)) + '" ' + ink("fill", VIOLET) + "/>" +
        text("lab", 372, 66, t.num(HILL, 1) + " kJ/mol") + text("num", px(-1), 222, vi ? "dưới" : "below") + text("num", px(0), 222, vi ? "phẳng" : "flat") + text("num", px(1), 222, vi ? "trên" : "above");
    },
  };
})());
