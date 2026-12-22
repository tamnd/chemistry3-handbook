/* P1, chapter 1: ten centimetres of foil, cut in half again and again. The strip is drawn at the same width until three
   atoms are left. When it has fewer than 50 atoms in a row, the atoms are drawn. */
chbFigure("halve-the-foil", (function () {
  var W = 400, H = 170, START = 0.1, ATOM = 255.1e-12, WIDE = 360;       // m, the start and the room of one atom of aluminium
  function row(cuts) { return START / Math.pow(2, cuts) / ATOM; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = row(v.cuts);
      return { nm: n * ATOM * 1e9, atoms: n, say: n < 1 ? "over" : n < 50 ? "atoms" : n * ATOM < 0.4e-6 ? "light" : n * ATOM < 1e-4 ? "lens" : "eye" };
    },
    draw: function (v, m, t) {
      var n = m.atoms, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d, k, r, y = 95, L = Math.min(WIDE, 124 * n), X = (W - L) / 2;
      var u = m.nm * 1e-9, unit = u >= 0.01 ? [100, "cm"] : u >= 1e-3 ? [1e3, "mm"] : u >= 1e-6 ? [1e6, "µm"] : [1e9, "nm"];
      out += '<line class="axis" x1="' + t.f2(X) + '" x2="' + t.f2(X + L) + '" y1="36" y2="36"/>';
      out += '<line class="axis" x1="' + t.f2(X) + '" x2="' + t.f2(X) + '" y1="30" y2="42"/><line class="axis" x1="' + t.f2(X + L) + '" x2="' + t.f2(X + L) + '" y1="30" y2="42"/>';
      out += '<text class="lab" x="200" y="25" text-anchor="middle">' + t.num(u * unit[0], u * unit[0] < 1 ? 2 : 1) + " " + unit[1] + "</text>";
      if (n >= 50) {
        out += '<rect class="ground" x="' + X + '" y="' + (y - 30) + '" width="' + L + '" height="60"/>';
      } else {
        d = L / n;
        r = Math.min(d / 2, 62);
        for (k = 0; k < Math.ceil(n); k++) {
          if (n < 1) out += '<circle class="dot" fill-opacity="0.35" r="62" cx="200" cy="' + (y + 5) + '"/>';
          else if ((k + 0.5) * d < L) out += '<circle class="dot" fill-opacity="0.6" r="' + t.f2(r) + '" cx="' + t.f2(X + (k + 0.5) * d) + '" cy="' + (n < 4 ? y + 5 : y) + '"/>';
        }
      }
      // where the next cut goes
      if (n >= 1) out += '<line class="force" stroke-dasharray="4 3" x1="200" x2="200" y1="46" y2="' + (n < 4 ? 166 : 140) + '"/>';
      return out;
    },
  };
})());
