/* S14, chapter 4: ethanol and dimethyl ether side by side. The places are those of the records in structures/, calculated shapes. */
chbFigure("one-formula-two-molecules", (function () {
  var S = chbSpace, W = 440, H = 220, SCALE = 40, MARK = "#0F6868", SAY = ["turn", "oxygen", "hydrogen"];
  var LEFT = { name: { en: "ethanol", vi: "ethanol" }, x: 112,
    atoms: [["C", -1.218, 0.267, 0], ["C", 0.046, -0.566, 0], ["O", 1.171, 0.3, 0], ["H", -1.25, 0.918, -0.88], ["H", -2.106, -0.371, 0], ["H", -1.25, 0.918, 0.88],
      ["H", 0.089, -1.199, 0.891], ["H", 0.089, -1.199, -0.891], ["H", 1.964, -0.263, 0]],
    bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [1, 6, 1], [1, 7, 1], [2, 8, 1]] };
  var RIGHT = { name: { en: "dimethyl ether", vi: "dimethyl ether" }, x: 328,
    atoms: [["C", 1.175, 0.266, 0], ["O", 0, -0.533, 0], ["C", -1.175, 0.266, 0], ["H", 1.213, 0.892, -0.897], ["H", 1.213, 0.892, 0.897], ["H", 2.044, -0.398, 0],
      ["H", -2.044, -0.398, 0], ["H", -1.213, 0.892, -0.897], ["H", -1.213, 0.892, 0.897]],
    bonds: [[0, 1, 1], [1, 2, 1], [0, 3, 1], [0, 4, 1], [0, 5, 1], [2, 6, 1], [2, 7, 1], [2, 8, 1]] };
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function oxygen(m) { return m.atoms.findIndex(function (a) { return a[0] === "O"; }); }
  function held(m, sort) {
    var o = oxygen(m), out = [];
    m.bonds.forEach(function (b) { var j = b[0] === o ? b[1] : b[1] === o ? b[0] : -1; if (j >= 0 && m.atoms[j][0] === sort) out.push(j); });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { left: held(LEFT, "C").length, right: held(RIGHT, "C").length, say: SAY[v.mark] }; },
    draw: function (v, m, t) {
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      [LEFT, RIGHT].forEach(function (one) {
        var o = { turn: v.turn, tilt: v.tilt, cx: one.x, cy: 98, scale: SCALE }, pieces = S.molecule(one, o, t.f2);
        (v.mark === 1 ? [oxygen(one)] : v.mark === 2 ? held(one, "H") : []).forEach(function (i) {
          var a = one.atoms[i], p = S.place([a[1], a[2], a[3]], o);
          pieces.push({ z: p.z + 0.01, svg: '<circle fill="none" stroke-width="3" ' + ink("stroke", MARK) + ' cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(0.5 * SCALE * p.f) + '"/>' });
        });
        out += S.paint(pieces) + '<text class="lab" x="' + one.x + '" y="' + (H - 12) + '" text-anchor="middle">' + (one.name[t.lang] || one.name.en) + "</text>";
      });
      return out;
    },
  };
})());
