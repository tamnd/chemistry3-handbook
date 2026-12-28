/* M2, chapter 2: the cell of sucrose. The reader moves a copy of the one molecule in the list along the 2_1 axis to its place. Edges in pm and
   places in parts of the edges, from the entry 3500015 of the Crystallography Open Database (data set six-records), without the hydrogen
   atoms. The still twin is figs/M2/m2-02-sugar.py (m2-02-one-molecule-two-places). */
chbFigure("one-molecule-two-places", (function () {
  var S = chbSpace, W = 440, H = 290, A = 778.9, B = 874.3, C = 1088.3, BETA = 102.76 * Math.PI / 180, BONDS = [];
  var LIST = [["O", 0.63189, 0.34908, 0.62279], ["O", 0.7136, 0.2018, 0.41867], ["O", 0.644, -0.0665, 0.6512], ["O", 0.2978, -0.0008, 0.69117], ["O", 0.2529, 0.3114, 0.77094], ["O", 0.60891, 0.40061, 0.82857], ["O", 0.684, 0.65323, 0.78776], ["O", 0.3785, 0.5127, 0.97], ["O", 0.9607, 0.5091, 0.67341], ["O", 1.0893, 0.65, 1.02195], ["O", 0.7957, 0.4295, 1.07412], ["C", 0.7053, 0.1955, 0.64075], ["C", 0.5578, 0.0769, 0.6265], ["C", 0.4362, 0.1116, 0.71451], ["C", 0.3651, 0.2728, 0.6871], ["C", 0.5149, 0.3897, 0.70028], ["C", 0.8157, 0.1767, 0.5431], ["C", 0.6306, 0.5556, 0.87572], ["C", 0.8718, 0.6862, 0.82381], ["C", 0.9441, 0.5804, 0.935], ["C", 0.7861, 0.5573, 0.99233], ["C", 0.4569, 0.6161, 0.8967], ["C", 0.9532, 0.6662, 0.711]];
  // x to the right, y up along b, z towards the reader
  function place(p) { return [A * p[0] + C * Math.cos(BETA) * p[2], B * p[1], C * Math.sin(BETA) * p[2]]; }
  var ATOMS = LIST.map(function (a) { return { kind: a[0], at: place(a.slice(1)) }; }), MID = place([0.5, 0.5, 0.5]);
  function gap(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  ATOMS.forEach(function (p, i) {
    ATOMS.slice(i + 1).forEach(function (q, j) {
      var most = p.kind === "C" && q.kind === "C" ? 165 : p.kind === "O" && q.kind === "O" ? 0 : 155;
      if (gap(p.at, q.at) < most) BONDS.push([i, i + 1 + j]);
    });
  });
  // the screw through the middle of the cell, done in part: s goes from 0 to 1
  function moved(p, s) {
    var w = Math.PI * s, x = p[0] - MID[0], z = p[2] - MID[2];
    return [MID[0] + x * Math.cos(w) + z * Math.sin(w), p[1] + s * B / 2, MID[2] + z * Math.cos(w) - x * Math.sin(w)];
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { up: v.part / 100 * B / 2, atoms: v.part === 100 ? 90 : 45, say: v.part === 0 ? "list" : v.part === 100 ? "there" : "way" }; },
    draw: function (v, m, t) {
      var all = [], vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: 145, cy: 146, scale: 0.153 }, i, j;
      function on(p) { return S.place([p[0] - MID[0], p[1] - MID[1], p[2] - MID[2]], o, true); }
      function line(p, q, look, z) { all.push({ z: z === undefined ? (p.z + q.z) / 2 : z, svg: "<line " + look + ' x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '"/>' }); }
      function part(p, q, s) { return { x: p.x + s * (q.x - p.x), y: p.y + s * (q.y - p.y), z: p.z + s * (q.z - p.z) }; }
      var corners = [];
      for (i = 0; i < 8; i++) corners.push([i & 1, (i >> 1) & 1, i >> 2]);
      var far = corners.reduce(function (a, b) { return on(place(b)).z < on(place(a)).z ? b : a; });
      for (i = 0; i < 8; i++) for (j = i + 1; j < 8; j++) if ([1, 2, 4].indexOf(i ^ j) >= 0) {
        var hid = corners[i] === far || corners[j] === far, p = on(place(corners[i])), q = on(place(corners[j]));
        for (var n = 0; n < 6; n++) line(part(p, q, n / 6), part(p, q, (n + 1) / 6), 'stroke="currentColor" stroke-width="' + (hid ? '0.9" stroke-dasharray="3 3"' : '1.5"'), hid ? -9999 : undefined);
      }
      for (n = 0; n < 16; n++) line(on([MID[0], B * (-0.12 + 1.24 * n / 16), MID[2]]), on([MID[0], B * (-0.12 + 1.24 * (n + 1) / 16), MID[2]]), 'stroke="#BE123C" stroke-width="1.8"');
      function show(places, dye) {
        var at = places.map(on);
        BONDS.forEach(function (b) {
          var p = at[b[0]], q = at[b[1]], half = part(p, q, 0.5);
          line(p, half, 'stroke="' + dye[ATOMS[b[0]].kind] + '" stroke-width="3.6"');
          line(half, q, 'stroke="' + dye[ATOMS[b[1]].kind] + '" stroke-width="3.6"');
        });
        at.forEach(function (p, i) { all.push({ z: p.z + 30, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="4.6" fill="' + dye[ATOMS[i].kind] + '" stroke="currentColor" stroke-width="0.7"/>' }); });
      }
      show(ATOMS.map(function (a) { return a.at; }), { C: "#43474D", O: "#C30503" });
      if (v.part > 0) show(ATOMS.map(function (a) { return moved(a.at, v.part / 100); }), { C: "#B1B3B6", O: "#EA9A99" });
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      var words = vi ? ["a = 778,9 pm", "b = 874,3 pm", "c = 1088,3 pm", "β = 102,76°", "", "xoay " + t.num(1.8 * v.part, 0) + "°", "lên " + t.num(m.up, 0) + " pm"] :
        ["a = 778.9 pm", "b = 874.3 pm", "c = 1088.3 pm", "β = 102.76°", "", "turned by " + t.num(1.8 * v.part, 0) + "°", "up by " + t.num(m.up, 0) + " pm"];
      words.forEach(function (w, i) { if (w) out += '<text class="lab" x="318" y="' + (84 + 22 * i) + '">' + w + "</text>"; });
      return out;
    },
  };
})());
