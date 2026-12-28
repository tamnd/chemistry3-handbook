/* M2, chapter 2: the seven crystal systems as boxes, each with the axes that force its shape. The boxes are the ones of the still picture,
   figs/M2/m2-02-cells.py (m2-02-seven-boxes). Lengths in pm, and ideal. */
chbFigure("seven-boxes", (function () {
  var S = chbSpace, W = 440, H = 290, D = Math.PI / 180, RED = "#BE123C";
  var KINDS = [
    { say: "tric", en: "triclinic", vi: "ba nghiêng", cell: [430, 350, 500, 80, 72, 68], free: 6, axes: [] },
    { say: "mono", en: "monoclinic", vi: "một nghiêng", cell: [450, 480, 340, 90, 112, 90], up: "b", free: 4, axes: [[[0.5, 0, 0.5], [0.5, 1, 0.5], 2]] },
    { say: "orth", en: "orthorhombic", vi: "trực thoi", cell: [330, 440, 520, 90, 90, 90], free: 3, axes: [[[0.5, 0.5, 0], [0.5, 0.5, 1], 2], [[0, 0.5, 0.5], [1, 0.5, 0.5], 2], [[0.5, 0, 0.5], [0.5, 1, 0.5], 2]] },
    { say: "tetr", en: "tetragonal", vi: "bốn phương", cell: [370, 370, 520, 90, 90, 90], free: 2, axes: [[[0.5, 0.5, 0], [0.5, 0.5, 1], 4]] },
    { say: "trig", en: "trigonal", vi: "ba phương", cell: [400, 400, 480, 90, 90, 120], free: 2, axes: [[[0, 0, 0], [0, 0, 1], 3]] },
    { say: "hexa", en: "hexagonal", vi: "sáu phương", cell: [400, 400, 480, 90, 90, 120], free: 2, axes: [[[0, 0, 0], [0, 0, 1], 6]] },
    { say: "cube", en: "cubic", vi: "lập phương", cell: [420, 420, 420, 90, 90, 90], free: 1, axes: [[[0, 0, 0], [1, 1, 1], 3], [[1, 0, 0], [0, 1, 1], 3], [[0, 1, 0], [1, 0, 1], 3], [[1, 1, 0], [0, 0, 1], 3]] },
  ];
  // x to the right, y up, z towards the reader. The edge c stands upright, or b in the monoclinic box.
  function place(k, p) {
    var c = k.cell, ca = Math.cos(c[3] * D), cb = Math.cos(c[4] * D), cg = Math.cos(c[5] * D), sg = Math.sin(c[5] * D), y = (ca - cb * cg) / sg;
    var q = [p[0] * c[0] + p[1] * c[1] * cg + p[2] * c[2] * cb, p[1] * c[1] * sg + p[2] * c[2] * y, p[2] * c[2] * Math.sqrt(1 - cb * cb - y * y)];
    return k.up === "b" ? q : [q[0], q[2], -q[1]];
  }
  function mark(x, y, order) {
    var r = 7, pts = [], n, w;
    if (order === 2) return '<path d="M ' + x + " " + (y - r) + " Q " + (x + r) + " " + y + " " + x + " " + (y + r) + " Q " + (x - r) + " " + y + " " + x + " " + (y - r) + ' Z" fill="' + RED + '"/>';
    for (n = 0; n < order; n++) { w = ({ 3: 90, 4: 45, 6: 0 }[order] + 360 * n / order) * D; pts.push((x + r * Math.cos(w)).toFixed(2) + "," + (y - r * Math.sin(w)).toFixed(2)); }
    return '<polygon points="' + pts.join(" ") + '" fill="' + RED + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { var k = KINDS[v.which - 1]; return { free: k.free, axes: k.axes.length, say: k.say }; },
    draw: function (v, m, t) {
      var k = KINDS[v.which - 1], vi = t.lang === "vi", all = [], mid = place(k, [0.5, 0.5, 0.5]), o = { turn: v.turn, tilt: v.tilt, cx: 145, cy: H / 2, scale: 0.29 };
      function at(p) { var q = place(k, p); return S.place([q[0] - mid[0], q[1] - mid[1], q[2] - mid[2]], o, true); }
      function line(p, q, look, from) { all.push({ z: from === undefined ? (p.z + q.z) / 2 : from, svg: "<line " + look + ' x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' }); }
      var corners = [], i, j;
      for (i = 0; i < 8; i++) corners.push([i & 1, (i >> 1) & 1, i >> 2]);
      var far = corners.reduce(function (a, b) { return at(b).z < at(a).z ? b : a; });
      for (i = 0; i < 8; i++) for (j = i + 1; j < 8; j++) if ([1, 2, 4].indexOf(i ^ j) >= 0) {
        var hid = corners[i] === far || corners[j] === far;
        line(at(corners[i]), at(corners[j]), 'stroke="currentColor" stroke-width="' + (hid ? '1" stroke-dasharray="4 4"' : '1.7"'), hid ? -9999 : undefined);
      }
      k.axes.forEach(function (a) {
        function on(s) { return at([0, 1, 2].map(function (n) { return a[0][n] + s * (a[1][n] - a[0][n]); })); }
        for (var n = 0; n < 12; n++) line(on(-0.14 + 1.28 * n / 12), on(-0.14 + 1.28 * (n + 1) / 12), 'stroke="' + RED + '" stroke-width="2"', on(-0.14 + 1.28 * (n + 0.5) / 12).z + 40);
        var e = on(1.14);
        all.push({ z: 9999, svg: mark(e.x, e.y, a[2]) });
      });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var c = k.cell, name = vi ? "hệ " + k.vi : k.en, equal = c[0] === c[1] ? (c[1] === c[2] ? "a = b = c" : "a = b") : (vi ? "a, b, c khác nhau" : "a, b, c differ");
      var right = c[3] === 90 && c[4] === 90 && c[5] === 90 ? (vi ? "ba góc vuông" : "three right angles") : c[5] === 120 ? (vi ? "góc ở đáy 120°" : "angle of the base 120°") : k.up ? (vi ? "hai góc vuông" : "two right angles") : (vi ? "không góc nào bị buộc" : "no angle is forced");
      [name, "", equal, right].forEach(function (w, n) { if (w) out += '<text class="lab" x="306" y="' + (112 + 23 * n) + '">' + w + "</text>"; });
      return out;
    },
  };
})());
