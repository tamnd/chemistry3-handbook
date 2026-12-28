/* Q2, chapter 11: two filled orbitals of water, turned into each other, and their density together. See figure.yaml. */
chbFigure("turn-the-orbitals-of-water", (function () {
  var W = 460, H = 214, BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#4B5563", N = 60, HALF = 1.65, SIDE = 138, BOHR = 0.529177210903;
  var E4 = -12.332, E5 = -10.64, C4 = [0.102974, -0.535, 0.0, -0.0, 0.772193, 0.283106, 0.283106], C5 = [-0.0, 0.0, 1.0, 0.0, -0.0, -0.0, -0.0];
  var ATOMS = [[0.0, 0.0, 0.0], [-0.0, 0.763, 0.597], [-0.0, -0.763, 0.597]]; // angstroms; the picture is the plane across the atoms, through oxygen
  var SET = [[0, "s", [130.70932, 4.2519433], [23.808861, 4.1122937], [6.4436083, 1.2816225]], [0, "s", [5.0331513, -0.239413], [1.1695961, 0.3202342], [0.380389, 0.2416856]], [0, "x", [5.0331513, 1.6754501], [1.1695961, 1.053568], [0.380389, 0.1669029]], [0, "y", [5.0331513, 1.6754501], [1.1695961, 1.053568], [0.380389, 0.1669029]], [0, "z", [5.0331513, 1.6754501], [1.1695961, 1.053568], [0.380389, 0.1669029]], [1, "s", [3.4252509, 0.2769344], [0.6239137, 0.2678389], [0.1688554, 0.0834737]], [2, "s", [3.4252509, 0.2769344], [0.6239137, 0.2678389], [0.1688554, 0.0834737]]]; // STO-3G: atom, kind, exponents with factors
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function wash(hex, part) { return "color-mix(in srgb, " + hex + " " + part + "%, var(--paper, #ffffff))"; }
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function parts(x, z) {
    return SET.map(function (f) {
      var a = ATOMS[f[0]], dx = (x - a[0]) / BOHR, dy = -a[1] / BOHR, dz = (z - a[2]) / BOHR, r2 = dx * dx + dy * dy + dz * dz, s = 0;
      f.slice(2).forEach(function (p) { s += p[1] * Math.exp(-p[0] * r2); });
      return s * (f[1] === "s" ? 1 : f[1] === "x" ? dx : f[1] === "y" ? dy : dz);
    });
  }
  function dot(c, p) { return c.reduce(function (s, k, i) { return s + k * p[i]; }, 0); }
  var A = [], B = [];
  for (var j = 0; j < N; j++) for (var i = 0; i < N; i++) {
    var p = parts(-HALF + 2 * HALF * (i + 0.5) / N, -HALF + 2 * HALF * (j + 0.5) / N); // z grows downward, the hydrogen side is below
    A.push(dot(C4, p)); B.push(dot(C5, p));
  }
  function map(x0, y0, look) {
    var out = "", d = SIDE / N;
    for (var j = 0; j < N; j++) for (var i = 0, from = 0, last = look(j * N); i <= N; i++) {
      var now = i < N ? look(j * N + i) : null;
      if (now === last) continue;
      if (last) out += '<rect x="' + (x0 + from * d).toFixed(1) + '" y="' + (y0 + j * d).toFixed(1) + '" width="' + ((i - from) * d + 0.15).toFixed(2) + '" height="' + (d + 0.15).toFixed(2) + '" style="fill:' + last + '"/>';
      from = i; last = now;
    }
    return out + '<rect x="' + x0 + '" y="' + y0 + '" width="' + SIDE + '" height="' + SIDE + '" style="fill:none;stroke:' + ink(GREY) + ';stroke-width:1"/><circle cx="' + (x0 + SIDE / 2) + '" cy="' + (y0 + SIDE / 2) + '" r="2.6" style="fill:var(--ink, #1a1a1a)"/>';
  }
  function hue(g) { var a = Math.abs(g); return a < 0.06 ? null : wash(g > 0 ? BLUE : ORANGE, a < 0.15 ? 22 : a < 0.3 ? 42 : 66); }
  function grey(g) { return g < 0.0036 ? null : wash(GREY, g < 0.02 ? 12 : g < 0.06 ? 28 : g < 0.15 ? 48 : 70); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.cos(v.angle * Math.PI / 180), s = Math.sin(v.angle * Math.PI / 180);
      return { one: c * c * E4 + s * s * E5, two: s * s * E4 + c * c * E5, coupling: Math.abs(c * s * (E5 - E4)), say: v.angle === 0 || v.angle === 90 ? "rows" : v.angle === 45 ? "ears" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", c = Math.cos(v.angle * Math.PI / 180), s = Math.sin(v.angle * Math.PI / 180), y = 34;
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += map(8, y, function (k) { return hue(c * A[k] + s * B[k]); }) + map(161, y, function (k) { return hue(c * B[k] - s * A[k]); });
      out += map(314, y, function (k) { var a = c * A[k] + s * B[k], b = c * B[k] - s * A[k]; return grey(a * a + b * b); });
      out += text("lab", 77, 22, vi ? "orbital thứ nhất" : "first orbital") + text("lab", 230, 22, vi ? "orbital thứ hai" : "second orbital") + text("lab", 383, 22, vi ? "cả hai cùng nhau" : "both together");
      return out + text("lab", 8, 198, vi ? "phía hydrogen ở dưới" : "the hydrogen side is below", "start");
    }
  };
})());
