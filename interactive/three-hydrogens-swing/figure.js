/* P4, chapter 8: the motions of three hydrogen atoms at the pass; the atoms move much less than drawn; see figure.yaml. */
chbFigure("three-hydrogens-swing", (function () {
  var S = chbSpace, W = 460, H = 210;
  // the energy above the pass (kJ/mol), fitted to data/P4/three-hydrogens/extract/near-the-pass.csv: in the change of both distances (pm), in the square of
  // the bend (degrees), and in the square of the change of one distance against the other (pm)
  var OUT = [3.504e-05,-0.002805,0.1508,-0.0005823,-3.212e-06], BEND = [3.909e-07,0.006245,1.76e-05], OVER = [-1.274e-08,7.504e-05,-0.02678,-7.756e-06], NAMES = ["swing", "bend", "over"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function poly(p, x) { return p.reduce(function (s, c) { return s * x + c; }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn" },
    model: function (v) {
      var r = v.kind === 1 ? 4 * v.go : 0, w = v.kind === 2 ? 20 * v.go : 0, d = v.kind === 3 ? 12 * v.go : 0;
      var e = v.kind === 1 ? poly(OUT, r) : v.kind === 2 ? poly(BEND, w * w) : poly(OVER, d * d);
      return { a: 93 + r + d, b: 93 + r - d, bend: Math.abs(w), e: v.go === 0 ? 0 : e, say: v.go === 0 ? "rest" : NAMES[v.kind - 1] };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: 8, cx: 160, cy: 104, scale: 1.05 }, vi = t.lang === "vi", g = v.go, x = 93, p, all = [], k, out;
      // drawn moves (pm): five times the real ones for the first motion, twice for the other two
      if (v.kind === 1) p = [[-x - 20 * g, 0, 0], [0, 0, 0], [x + 20 * g, 0, 0]];
      else if (v.kind === 2) p = [[-x, 11 * g, 0], [0, -22 * g, 0], [x, 11 * g, 0]];
      else p = [[-x - 8 * g, 0, 0], [16 * g, 0, 0], [x - 8 * g, 0, 0]];
      p = p.map(function (q) { return S.place(q, o, true); });
      for (k = 0; k < 2; k++) all.push({ z: -1000, svg: line("", p[k].x, p[k].y, p[k + 1].x, p[k + 1].y, ' stroke-width="3" stroke-dasharray="5 4" ' + ink("stroke", k ? "#1D4ED8" : "#B45309")) });
      p.forEach(function (q) {
        all.push({ z: q.z, svg: '<circle r="19" fill="#D6D9DE" stroke="#475569" stroke-width="1.4" cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '"/><text x="' + t.f2(q.x) + '" y="' + t.f2(q.y + 6) + '" text-anchor="middle" font-size="17" fill="#1a1a1a">H</text>' });
      });
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      // the energy as a height above or below the pass
      out += line("axis", 356, 110, 444, 110) + text("num", 356, 24, vi ? "năng lượng so với đèo" : "energy, from the pass", "middle");
      out += '<g ' + ink("fill", m.e < 0 ? "#BE123C" : "#0F6868") + '><rect fill-opacity="0.5" x="384" width="32" y="' + t.f2(m.e < 0 ? 110 : 110 - 24 * m.e) + '" height="' + t.f2(24 * Math.abs(m.e)) + '"/></g>';
      out += text("lab", 400, m.e < 0 ? 100 : 128, (m.e > 0 ? "+" : "") + t.num(m.e, 2) + " kJ/mol");
      return out + text("num", 12, H - 10, vi ? "chuyển động được vẽ lớn hơn thật " + (v.kind === 1 ? 5 : 2) + " lần" : "moves drawn " + (v.kind === 1 ? 5 : 2) + " times too large", "start");
    },
  };
})());
