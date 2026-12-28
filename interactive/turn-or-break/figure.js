/* M2, Chapter 14: a net that turns and a net that is taken apart and built anew; see figure.yaml. */
chbFigure("turn-or-break", (function () {
  var W = 460, H = 400, COLS = 8, ROWS = 6, U = 27, H3 = Math.sqrt(3) / 2, LINE = "#1F2328";
  var BLUE = ["#8EA6EB", "#C3D0F5"], ORANGE = ["#DAAA84", "#EDD6C4"];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s) { return '<text class="lab" x="' + x + '" y="' + y + '">' + s + "</text>"; }
  function mix(k) { return k >= 4 ? ORANGE : BLUE; }

  // The atoms after k steps, in units of a bond: two columns of the square net at a time have gone over into the honeycomb at the right.
  function places(k) {
    var left = COLS - 2 * k, x0 = left ? left + 0.3 : 0, old = [], fresh = [], i, j, s;
    for (i = 0; i < left; i++) for (j = 0; j < ROWS; j++) old.push([i, j - (ROWS - 1) / 2]);
    for (i = 0; i < k; i++) for (j = 0; j < ROWS; j++) for (s = 0; s < 2; s++) fresh.push([x0 + 3 * i + s + (j % 2 ? 1.5 : 0), H3 * (j - (ROWS - 1) / 2)]);
    return { old: old, fresh: fresh };
  }
  function bonds(atoms) {
    var out = [], i, j;
    for (i = 0; i < atoms.length; i++) for (j = i + 1; j < atoms.length; j++) {
      if (Math.abs(Math.sqrt(Math.pow(atoms[i][0] - atoms[j][0], 2) + Math.pow(atoms[i][1] - atoms[j][1], 2)) - 1) < 1e-6) out.push([atoms[i], atoms[j]]);
    }
    return out;
  }
  var ALL = bonds(places(0).old).length;

  function squares(k, t) {
    var out = [], side = 42, a = (16 - 4 * k) * Math.PI / 180, step = side * Math.SQRT2 * Math.cos(a), r = side / Math.SQRT2, i, j, n, sense, x, y, p;
    for (i = 0; i < 6; i++) for (j = 0; j < 3; j++) {
      sense = (i + j) % 2 ? -1 : 1;
      x = W / 2 + (i - 2.5) * step;
      y = 112 + (j - 1) * step;
      p = [];
      for (n = 0; n < 4; n++) p.push(t.f2(x + r * Math.cos(sense * a + n * Math.PI / 2)) + "," + t.f2(y + r * Math.sin(sense * a + n * Math.PI / 2)));
      out.push('<polygon points="' + p.join(" ") + '" fill="' + mix(k)[(i + j) % 2] + '" stroke="' + LINE + '" stroke-width="1.2"/>');
    }
    return out.join("");
  }
  function net(k, t) {
    var all = places(k), xs = all.old.concat(all.fresh).map(function (p) { return p[0]; }), mid = (Math.min.apply(null, xs) + Math.max.apply(null, xs)) / 2, out = [];
    function x(p) { return t.f2(W / 2 + U * (p[0] - mid)); }
    function y(p) { return t.f2(312 + U * p[1]); }
    [[all.old, "#1D4ED8", "#8EA6EB"], [all.fresh, "#B45309", "#DAAA84"]].forEach(function (one) {
      bonds(one[0]).forEach(function (b) { out.push('<line x1="' + x(b[0]) + '" y1="' + y(b[0]) + '" x2="' + x(b[1]) + '" y2="' + y(b[1]) + '" stroke-width="3" ' + ink("stroke", one[1]) + "/>"); });
      one[0].forEach(function (p) { out.push('<circle cx="' + x(p) + '" cy="' + y(p) + '" r="6" fill="' + one[2] + '" stroke="' + LINE + '" stroke-width="1"/>'); });
    });
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = places(v.step);
      return { links: 0, cut: ALL - bonds(all.old).length, made: bonds(all.fresh).length, say: v.step === 0 ? "cold" : v.step === 4 ? "hot" : "way" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + text(10, 20, vi ? "xoay" : "turn") + squares(v.step, t) +
        '<line x1="10" x2="' + (W - 10) + '" y1="214" y2="214" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>" + text(10, 234, vi ? "phá vỡ" : "break") + net(v.step, t);
    },
  };
})());
