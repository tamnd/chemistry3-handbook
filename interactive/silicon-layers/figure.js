/* F3, chapter 13: a block of 64 silicon atoms to turn; see figure.yaml. The places are those of figs/F3/f3-13-silicon-cell.py,
   and the colours those of figs/F3/_f3_13.py, mixed with the ink of the page so that they are light on a dark page. */
chbFigure("silicon-layers", (function () {
  var S = chbSpace, W = 400, H = 300, MID = 0.875, SCALE = 92, READ = "#4C7391", MINE = "#B3471B", ATOMS = [];
  var CELL = [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5], [0.25, 0.25, 0.25], [0.75, 0.75, 0.25], [0.75, 0.25, 0.75], [0.25, 0.75, 0.75]];
  [0, 1].forEach(function (i) { [0, 1].forEach(function (j) { [0, 1].forEach(function (k) {
    CELL.forEach(function (p) {
      ATOMS.push({ at: [p[0] + i - MID, p[2] + k - MID, MID - p[1] - j], mine: !(i || j || k) });
    });
  }); }); });

  function across(p, turn) {
    var a = turn * Math.PI / 180;
    return p[0] * Math.cos(a) + p[2] * Math.sin(a);
  }
  /* places across the picture that differ by more than 0.02 of a cell edge */
  function rows(turn) {
    var x = ATOMS.map(function (a) { return across(a.at, turn); }).sort(function (p, q) { return p - q; }), n = 1, k;
    for (k = 1; k < x.length; k++) if (x[k] - x[k - 1] > 0.02) n++;
    return n;
  }
  function mix(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--ink, #1a1a1a))"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      return { rows: rows(v.turn), say: v.turn === 45 ? "layers" : v.turn % 90 === 0 ? "side" : "cloud" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2 - 4, scale: SCALE }, all = [], out, x0, x1, gap, vi = t.lang === "vi";
      ATOMS.forEach(function (a) {
        var q = S.place(a.at, o, true), hex = a.mine ? MINE : READ;
        all.push({ z: q.z, svg: '<circle cx="' + t.f2(q.x) + '" cy="' + t.f2(q.y) + '" r="' + t.f2(6.4 + 0.6 * q.z) + '" stroke-width="1" style="fill:' +
          mix(hex, 88) + ";fill-opacity:0.75;stroke:" + mix(hex, 75) + '"/>' });
      });
      out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      if (m.say !== "cloud") {
        gap = SCALE * (m.say === "layers" ? 1 / Math.sqrt(8) : 0.25);
        x0 = m.say === "layers" ? W / 2 : W / 2 - 0.5 * gap;
        x1 = x0 + gap;
        out += '<line class="ref" x1="' + t.f2(x0) + '" y1="28" x2="' + t.f2(x0) + '" y2="' + (H - 24) + '"/><line class="ref" x1="' + t.f2(x1) + '" y1="28" x2="' +
          t.f2(x1) + '" y2="' + (H - 24) + '"/><text class="lab" x="' + t.f2((x0 + x1) / 2) + '" y="' + (H - 8) + '" text-anchor="middle">' + (m.say === "layers" ? 192 : 136) + " pm</text>";
      }
      return out + '<text class="lab" x="8" y="16" text-anchor="start">' + (vi ? "đỏ: 8 nguyên tử của một ô mạng" : "red: the 8 atoms of one cell") + "</text>";
    },
  };
})());
