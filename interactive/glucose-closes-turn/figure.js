/* O2, chapter 2: glucose open and closed, as models that turn. `chb model glucose-open` and `chb model beta-d-glucose` print the
   places, which are calculated shapes. The new bond of the ring has a wide band, and a ring marks carbon atom 1. */
chbFigure("glucose-closes-turn", (function () {
  var S = chbSpace, W = 420, H = 262, TEAL = "#0F6B66";
  var FORMS = [
    { atoms: [["O", -3.411, 1.235, -0.299], ["C", -2.397, 0.666, -0.702], ["C", -1.766, -0.493, 0.05], ["O", -2.477, -0.752, 1.274],
      ["C", -0.308, -0.207, 0.435], ["O", 0.178, -1.346, 1.186], ["C", 0.617, 0.057, -0.771], ["O", 0.335, -0.918, -1.792], ["C",
      2.123, -0.016, -0.437], ["O", 2.48, -1.373, -0.129], ["C", 2.555, 0.914, 0.699], ["O", 2.071, 2.233, 0.485], ["H", -1.931,
      0.941, -1.662], ["H", -1.857, -1.397, -0.559], ["H", -3.366, -0.354, 1.157], ["H", -0.265, 0.644, 1.125], ["H", -0.571,
      -1.583, 1.777], ["H", 0.383, 1.037, -1.2], ["H", 0.945, -1.665, -1.614], ["H", 2.679, 0.247, -1.346], ["H", 1.852, -1.662,
      0.573], ["H", 3.649, 0.939, 0.759], ["H", 2.192, 0.556, 1.668], ["H", 2.476, 2.796, 1.169]],     bonds: [[0, 1, 2], [1, 2,
      1], [2, 3, 1], [2, 4, 1], [4, 5, 1], [4, 6, 1], [6, 7, 1], [6, 8, 1], [8, 9, 1], [8, 10, 1], [10, 11, 1], [1, 12, 1], [2,
      13, 1], [3, 14, 1], [4, 15, 1], [5, 16, 1], [6, 17, 1], [7, 18, 1], [8, 19, 1], [9, 20, 1], [10, 21, 1], [10, 22, 1], [11,
      23, 1]] },
    { atoms: [["C", 2.437, 1.103, -0.293], ["C", 1.071, 0.623, 0.218], ["C", 0.758, -0.796, -0.289], ["C", -0.626, -1.223, 0.203],
      ["C", -1.67, -0.182, -0.191], ["C", -1.223, 1.205, 0.3], ["O", 0.057, 1.545, -0.211], ["O", -2.162, 2.158, -0.179], ["O",
      -2.939, -0.552, 0.369], ["O", -0.95, -2.502, -0.362], ["O", 1.739, -1.737, 0.161], ["O", 3.509, 0.357, 0.274], ["H", 2.494,
      1.031, -1.385], ["H", 2.586, 2.157, -0.038], ["H", 1.113, 0.617, 1.317], ["H", 0.773, -0.818, -1.386], ["H", -0.618, -1.373,
      1.29], ["H", -1.801, -0.181, -1.28], ["H", -1.228, 1.259, 1.395], ["H", -1.821, 3.015, 0.132], ["H", -3.532, 0.201, 0.17],
      ["H", -1.901, -2.633, -0.17], ["H", 1.35, -2.617, -0.034], ["H", 3.247, -0.589, 0.242]],     bonds: [[0, 1, 1], [1, 2, 1],
      [2, 3, 1], [3, 4, 1], [4, 5, 1], [5, 6, 1], [6, 1, 1], [5, 7, 1], [4, 8, 1], [3, 9, 1], [2, 10, 1], [0, 11, 1], [0, 12, 1],
      [0, 13, 1], [1, 14, 1], [2, 15, 1], [3, 16, 1], [4, 17, 1], [5, 18, 1], [7, 19, 1], [8, 20, 1], [9, 21, 1], [10, 22, 1],
      [11, 23, 1]] }
  ];
  var ONE = [1, 5], NEW = [5, 6];                        // carbon atom 1 in each form, and the new bond of the ring
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function near(f, i) {
    return f.bonds.filter(function (b) { return b[0] === i || b[1] === i; }).map(function (b) { return b[0] === i ? b[1] : b[0]; });
  }
  function rest(f, a, b) {                               // is there another way from a to b than the bond between them? How long is it?
    var far = {}, turn = [a], k;
    far[a] = 1;
    for (k = 0; k < turn.length; k++) {
      near(f, turn[k]).forEach(function (n) {
        if (!far[n] && !(turn[k] === a && n === b)) { far[n] = far[turn[k]] + 1; turn.push(n); }
      });
    }
    return far[b] || 0;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var f = FORMS[v.pick], one = ONE[v.pick], oh = 0, ring = 0;
      f.atoms.forEach(function (a, i) {
        if (a[0] === "O" && near(f, i).some(function (n) { return f.atoms[n][0] === "H"; })) oh++;
      });
      near(f, one).forEach(function (n) { ring = Math.max(ring, rest(f, one, n)); });
      return { atoms: f.atoms.length, ring: ring, oh: oh, near: near(f, one).filter(function (n) { return f.atoms[n][0] === "O"; }).length,
        say: v.pick ? "ring" : "open" };
    },
    draw: function (v, m, t) {
      var f = FORMS[v.pick], o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 32 };
      function spot(i) {
        var c = S.molecule({ atoms: [f.atoms[i]], bonds: [] }, o, t.f2)[0], q = /cx="([-.\d]+)" cy="([-.\d]+)"/.exec(c.svg);
        return { x: +q[1], y: +q[2], z: c.z };
      }
      var parts = S.molecule(f, o, t.f2), p = spot(ONE[v.pick]), a, b;
      if (v.pick) {
        a = spot(NEW[0]); b = spot(NEW[1]);
        parts.push({ z: (a.z + b.z) / 2 - 0.01, svg: '<line x1="' + a.x + '" y1="' + a.y + '" x2="' + b.x + '" y2="' + b.y + '" stroke-width="13" stroke-linecap="round" opacity="0.55" ' + ink("stroke", TEAL) + "/>" });
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(parts) +
        '<circle cx="' + p.x + '" cy="' + p.y + '" r="17" fill="none" stroke-width="2" ' + ink("stroke", TEAL) + "/>" +
        '<text class="lab" text-anchor="middle" x="' + t.f2(p.x) + '" y="' + t.f2(p.y - 22) + '" ' + ink("fill", TEAL, "font-size:15px;font-weight:700") + ">1</text>";
    }
  };
})());
