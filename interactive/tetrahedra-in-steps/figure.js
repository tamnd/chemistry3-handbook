/* E4, chapter 3: four skeletons of tetrahedra from above. Lengths in units of one edge. See figure.yaml. */
chbFigure("tetrahedra-in-steps", (function () {
  var W = 440, H = 270, FACE = "#E5E7EB", INK = "#1a1a1a", R = 1 / Math.sqrt(3), P = Math.PI / 180, TILT = 14;
  var SHARED = [0, 2, 3, 4], NAMES = ["single", "chain", "sheet", "frame"], SIZE = [92, 66, 40, 70];
  var LIST = [[[-1.5, 0.35, 90], [0, -0.35, 30], [1.5, 0.35, 90]], [], [], []], i, j, a;
  for (i = 0; i < 6; i++) LIST[1].push([(i - 2.5) / 2, i % 2 ? -R / 2 : R / 2, i % 2 ? -90 : 90]);
  // a sheet: a ring of six and the six that hang on it
  for (i = 0; i < 6; i++) {
    a = 60 * i;
    LIST[2].push([2 * R * Math.cos(a * P), 2 * R * Math.sin(a * P), a]);
    LIST[2].push([4 * R * Math.cos(a * P), 4 * R * Math.sin(a * P), a + 180]);
  }
  for (i = -2; i < 3; i++) for (j = -1; j < 2; j++) LIST[3].push([i, j, (i + j) % 2 ? TILT : -TILT]);
  function corners(p, frame) {
    return (frame ? [0, 90, 180, 270] : [0, 120, 240]).map(function (b) {
      var r = frame ? 0.5 / Math.cos(TILT * P) : R;
      return [p[0] + r * Math.cos((p[2] + b) * P), p[1] + r * Math.sin((p[2] + b) * P)];
    });
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = SHARED[v.step];
      return { shared: s, ratio: 4 - s / 2, charge: s - 4, say: NAMES[v.step] };
    },
    draw: function (v, m, t) {
      var k = SIZE[v.step], frame = v.step === 3, vi = t.lang === "vi";
      function X(p) { return t.f2(W / 2 + k * p[0]); }
      function Y(p) { return t.f2(H / 2 + 14 - k * p[1]); }
      function dot(p, r, both) { return '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="' + r + '" fill="' + (both ? INK : "#ffffff") + '" stroke="' + (both ? "#ffffff" : INK) + '" stroke-width="1.3"/>'; }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], top = [];
      LIST[v.step].forEach(function (p) {
        var q = corners(p, frame);
        out.push('<polygon points="' + q.map(function (c) { return X(c) + "," + Y(c); }).join(" ") + '" fill="' + FACE + '" style="stroke:var(--ink, #1a1a1a);stroke-width:1.3;stroke-linejoin:round"/>');
        if (frame) [[0, 2], [1, 3]].forEach(function (d) { out.push('<line x1="' + X(q[d[0]]) + '" y1="' + Y(q[d[0]]) + '" x2="' + X(q[d[1]]) + '" y2="' + Y(q[d[1]]) + '" stroke="#6B7280" stroke-width="0.9"/>'); });
        // in a chain the two corners on the line are shared, and the piece goes on at its ends
        q.forEach(function (c) { top.push(dot(c, 5.5, v.step > 1 || (v.step === 1 && Math.abs(c[1]) < 1e-6))); });
        if (!frame) top.push(dot(p, 6.5, false));                 // the corner that points at you
      });
      out = out.concat(top);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="28"/>');
      out.push('<circle cx="14" cy="14" r="5.5" fill="#ffffff" stroke="#1a1a1a" stroke-width="1.3"/><text class="lab" x="26" y="18">' + (vi ? "đỉnh của riêng nó" : "a corner of its own") + "</text>");
      out.push('<circle cx="240" cy="14" r="5.5" fill="#1a1a1a" stroke="#ffffff" stroke-width="1.3"/><text class="lab" x="252" y="18">' + (vi ? "đỉnh chung của hai" : "a corner of two") + "</text>");
      return out.join("");
    }
  };
})());
