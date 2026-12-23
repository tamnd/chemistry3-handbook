/* S14, chapter 9: 24 molecules of water from 20 to 3000 degrees Celsius. Below 100 degrees they are a liquid. Above it they are far
   apart, and near the end some are broken into hydrogen and oxygen. The share of broken molecules follows from the free energy
   250 - 0.0575 T in kJ/mol for H2O = H2 + 1/2 O2, at the usual pressure of the air. The still picture is
   figs/S14/s14-09-heat-until-it-goes.py. */
chbFigure("heat-until-it-goes", (function () {
  var S = chbSpace, W = 420, H = 230, SCALE = 15, ACROSS = 8, DOWN = 3, OH = 0.96, HALF = 52.25 * Math.PI / 180;

  function broken(t) {
    var T = t + 273.15, big = Math.exp(-(250 - 0.0575 * T) / (0.008314462 * T)), low = 0, high = 1, a = 0.5;
    for (var k = 0; k < 100; k++) {
      a = (low + high) / 2;
      if (a / (1 - a) * Math.sqrt(a / 2 / (1 + a / 2)) < big) low = a; else high = a;
    }
    return a;
  }

  // A number between -1 and 1 that is the same each time for the same n.
  function chance(n) { var x = Math.sin(12.9898 * n + 4.1) * 43758.5453; return 2 * (x - Math.floor(x)) - 1; }

  function two(m, s, x, y, d, a) {
    var n = m.atoms.length, u = [d / 2 * Math.cos(a), d / 2 * Math.sin(a)];
    m.atoms.push([s, x - u[0], y - u[1], 0], [s, x + u[0], y + u[1], 0]);
    m.bonds.push([n, n + 1, s === "O" ? 2 : 1]);
  }
  function water(m, x, y, a) {
    var n = m.atoms.length;
    m.atoms.push(["O", x, y, 0], ["H", x + OH * Math.cos(a - HALF), y + OH * Math.sin(a - HALF), 0], ["H", x + OH * Math.cos(a + HALF), y + OH * Math.sin(a + HALF), 0]);
    m.bonds.push([n, n + 1, 1], [n, n + 2, 1]);
  }

  function molecules(v, pairs) {
    var m = { atoms: [], bonds: [] }, gas = v.t >= 100, wide = gas ? 3.3 : 2.55, high = gas ? 4.6 : 2.2;
    for (var k = 0; k < ACROSS * DOWN; k++) {
      var i = k % ACROSS, j = Math.floor(k / ACROSS), step = Math.floor(v.t / 20), slot = Math.floor(k / 2);
      var x = wide * (i - (ACROSS - 1) / 2) + (gas ? 0.35 : 0.2) * chance(k + 31 * step) + (gas ? 0 : 0.5 * (j % 2) - 0.25);
      var y = (gas ? high * (1 - j) : high * j - 5.7) + (gas ? 0.7 : 0.15) * chance(k + 57 * step + 0.5);
      var a = Math.PI * chance(k + 7 * (gas ? step : 1));
      if ((slot * 5) % 12 >= pairs) water(m, x, y, a);
      else if (k % 2) two(m, "H", x, y, 0.74, a);
      else { two(m, "O", x, y - 0.65, 1.21, 0.3 * chance(k)); two(m, "H", x, y + 0.75, 0.74, 0.5 * chance(k + 3)); }
    }
    return m;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = v.t < 100 ? 0 : broken(v.t), pairs = Math.round(ACROSS * DOWN * share / 2);
      return { broken: 1000 * share, pairs: pairs, say: v.t < 100 ? "liquid" : share < 0.001 ? "gas" : pairs ? "broken" : "few" };
    },
    draw: function (v, m, t) {
      var o = { turn: 0, tilt: 0, cx: W / 2, cy: H / 2, scale: SCALE };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + '<path class="line" d="M8 8V' + (H - 8) + "H" + (W - 8) + 'V8"/>' +
        S.paint(S.molecule(molecules(v, m.pairs), o, t.f2));
    },
  };
})());
