/* F5, chapter 11: the numbers that spread over a molecule. The start is the count of the neighbours, and in each round an atom
   gets the sum of the old numbers of its neighbours. The still twin is figs/F5/f5-11-same.py. */
chbFigure("numbers-that-spread", (function () {
  var W = 440, H = 250, S = 78, BLUE = "#1D4ED8", LOST = "#B45309";
  var ALL = [
    { at: [[1.3, 0.75], [0.43, 0.25], [0.43, -0.75], [-0.43, 0.75], [-1.3, 0.25]], bonds: [[1, 2], [2, 3], [2, 4], [4, 5]] },
    { at: [[-1.73, 0], [-0.73, 0], [-0.14, 0.81], [0.81, 0.5], [0.81, -0.5], [-0.14, -0.81]], bonds: [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [2, 6]] },
  ];

  function near(mol, k) { return mol.bonds.filter(function (b) { return b[0] === k || b[1] === k; }).map(function (b) { return b[0] === k ? b[1] : b[0]; }); }
  function rounds(mol) {
    var now = mol.at.map(function (_, i) { return near(mol, i + 1).length; }), out = [now];
    for (var r = 0; r < 3; r++) {
      now = now.map(function (_, i) { return near(mol, i + 1).reduce(function (s, j) { return s + now[j - 1]; }, 0); });
      out.push(now);
    }
    return out;
  }
  var NUMBERS = ALL.map(rounds);
  function free(mol, k) {                                       // the middle of the widest gap between the bonds of an atom
    var p = mol.at[k - 1], used = near(mol, k).map(function (j) { return Math.atan2(mol.at[j - 1][1] - p[1], mol.at[j - 1][0] - p[0]); }).sort(function (a, b) { return a - b; });
    var best = [0, 0];
    used.forEach(function (a, i) {
      var gap = i + 1 < used.length ? used[i + 1] - a : used[0] + 2 * Math.PI - a;
      if (gap > best[0] + 0.001) best = [gap, a + gap / 2];
    });
    return best[1];
  }
  function atom(v) { return Math.min(v.atom, ALL[v.which - 1].at.length); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = NUMBERS[v.which - 1][v.round];
      return { number: now[atom(v) - 1], kinds: now.filter(function (x, i) { return now.indexOf(x) === i; }).length, say: v.round ? "round" : "start" };
    },
    draw: function (v, m, t) {
      var mol = ALL[v.which - 1], now = NUMBERS[v.which - 1][v.round], old = v.round ? NUMBERS[v.which - 1][v.round - 1] : null, k = atom(v), from = near(mol, k);
      var at = mol.at.map(function (p) { return [W / 2 + S * p[0], 112 - S * p[1]]; }), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function hue(what, colour) { return what + ":color-mix(in srgb, " + colour + " 76%, var(--ink, #1a1a1a))"; }
      mol.bonds.forEach(function (b) {
        var p = at[b[0] - 1], q = at[b[1] - 1], lit = b.indexOf(k) >= 0;
        out.push('<path d="M' + t.f2(p[0]) + " " + t.f2(p[1]) + "L" + t.f2(q[0]) + " " + t.f2(q[1]) + '" stroke-width="' + (lit ? 4 : 2) + '" style="' + (lit ? hue("stroke", BLUE) : "stroke:currentColor") + '"/>');
      });
      at.forEach(function (p, i) {
        var me = i + 1 === k, gives = from.indexOf(i + 1) >= 0, c = 'cx="' + t.f2(p[0]) + '" cy="' + t.f2(p[1]) + '" r="19"';
        out.push("<circle " + c + ' class="bg"/><circle ' + c + ' fill="' + (me ? LOST : gives ? BLUE : "none") + '" fill-opacity="0.22" stroke-width="' + (me || gives ? 2.6 : 1.2) + '" style="' +
          (me || gives ? hue("stroke", me ? LOST : BLUE) : "stroke:currentColor") + '"/><text x="' + t.f2(p[0]) + '" y="' + t.f2(p[1] + 6) + '" font-size="17" text-anchor="middle" fill="currentColor">' + now[i] + "</text>");
        out.push('<text x="' + t.f2(p[0] + 30 * Math.cos(free(mol, i + 1))) + '" y="' + t.f2(p[1] + 4.5 - 30 * Math.sin(free(mol, i + 1))) + '" font-size="12" text-anchor="middle" fill="currentColor">' + (i + 1) + "</text>");
      });
      var word = t.lang === "vi" ? "Nguyên tử " : "Atom ", sum = old ? from.map(function (j) { return old[j - 1]; }).join(" + ") : from.map(function () { return "1"; }).join(" + ");
      out.push('<text x="' + W / 2 + '" y="234" font-size="16" text-anchor="middle" fill="currentColor">' + word + k + ": " + sum + (from.length > 1 ? " = " + now[k - 1] : "") + "</text>");
      return out.join("");
    },
  };
})());
