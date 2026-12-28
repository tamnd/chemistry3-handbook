/* M3, chapter 1: diamond and graphite, two nets of one atom that can be turned. See figure.yaml. In space x goes right, y up and z toward the reader; lengths in nm. */
chbFigure("carbon-three-ways", (function () {
  var S = chbSpace, W = 440, H = 320, MOLE = 6.02214076e23, CARBON = 12.011;
  var CUBE = Math.cbrt(8 * CARBON / (MOLE * 3.515)) * 1e7, EDGE = 0.2464, HIGH = 0.6711;

  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  function diamond() {                                          // the first atom stands in the middle
    var out = [], base = [[0, 0, 0], [0.5, 0.5, 0], [0.5, 0, 0.5], [0, 0.5, 0.5]], i, j, k, s;
    for (i = -2; i < 3; i++) for (j = -2; j < 3; j++) for (k = -2; k < 3; k++) for (s = 0; s < 2; s++) base.forEach(function (b) {
      var p = [i + b[0] + s / 4, j + b[1] + s / 4, k + b[2] + s / 4].map(function (x) { return x * CUBE; });
      if (far(p, [0, 0, 0]) < 0.4) out.push(p);
    });
    return out;
  }
  function graphite() {
    var out = [], b = EDGE / Math.sqrt(3), l, i, j, s;
    for (l = -1; l < 2; l++) for (i = -6; i < 7; i++) for (j = -6; j < 7; j++) for (s = 0; s < 2; s++) {
      var p = [EDGE * (i + j / 2), l * HIGH / 2, b * (1.5 * j + s + (l ? 1 : 0))];
      if (Math.hypot(p[0], p[2]) < 0.46) out.push(p);
    }
    return out;
  }
  function net(which) {
    var atoms = which === 1 ? diamond() : graphite(), first, near = 9;
    atoms.sort(function (p, q) { return far(p, [0, 0, 0]) - far(q, [0, 0, 0]); });
    first = atoms[0];
    atoms.slice(1).forEach(function (p) { near = Math.min(near, far(p, first)); });
    return { atoms: atoms, near: near, partners: atoms.slice(1).filter(function (p) { return far(p, first) < 1.1 * near; }).length };
  }
  var NETS = [net(1), net(2)];

  /* From above, the sheets over and under the middle one are pale, so that they do not hide the partners of the red atom. */
  function pale(v, p) { return v.net === 2 && Math.abs(v.tilt) >= 45 && Math.abs(p[1]) > 0.1 ? ' opacity="0.25"' : ""; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var n = NETS[v.net - 1], box = v.net === 1 ? Math.pow(CUBE, 3) / 8 : EDGE * EDGE * Math.sqrt(3) / 2 * HIGH / 4, up = Math.abs(v.tilt), say;
      if (v.net === 1) say = up <= 5 && Math.abs(v.turn) % 90 === 45 ? "channels" : "net";
      else say = up <= 15 ? "sheets" : up >= 60 ? "rings" : "slant";
      return { partners: n.partners, near: n.near, density: CARBON / MOLE / (box * 1e-21), say: say };
    },
    draw: function (v, m, t) {
      var n = NETS[v.net - 1], o = { turn: v.turn, tilt: v.tilt, cx: 220, cy: 165, scale: v.net === 1 ? 330 : 270 }, pieces = [], i, j, k, a, b, p, q;
      function mix(r, s) { return S.place([0, 1, 2].map(function (x) { return r[x] + s * (q[x] - r[x]); }), o); }
      for (i = 0; i < n.atoms.length; i++) {
        p = n.atoms[i];
        a = S.place(p, o);
        pieces.push({ z: a.z + 0.02, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="' + t.f2((i ? 7 : 9) * a.f) + '" fill="' + (i === 0 ? "#DC2626" : far(p, n.atoms[0]) < 1.1 * n.near ? "#F59E0B" : "#4B5563") + '" stroke="#111827" stroke-width="1"' + pale(v, p) + "/>" });
        for (j = i + 1; j < n.atoms.length; j++) {
          q = n.atoms[j];
          if (far(p, q) < 1.1 * n.near) for (k = 0; k < 6; k++) {
            a = mix(p, k / 6);
            b = mix(p, (k + 1) / 6);
            pieces.push({ z: (a.z + b.z) / 2, svg: '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" stroke="#6B7280" stroke-width="3"' + pale(v, p) + "/>" });
          }
        }
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(pieces) + '<text class="lab" x="16" y="28">' + (t.lang === "vi" ? ["kim cương", "than chì"] : ["diamond", "graphite"])[v.net - 1] + "</text>";
    },
  };
})());
