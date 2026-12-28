/* P2, chapter 3: a molecule of the methane flame that turns, with a bar for the price of one shared electron pair. The places
   are those of the records in structures/. The pairs are counted from the bonds, and the prices are the atoms less the
   value of formation, from thermo/nbs270.yaml. */
chbFigure("methane-3d", (function () {
  var S = chbSpace, W = 440, H = 230, IN = "#0284C7", OUT = "#B45309";
  var ATOM = { C: 716.68, H: 217.97, O: 249.17 };
  var LIST = [
    { name: "CH4", say: "methane", h: -74.81, atoms: [["C", 0, 0, 0], ["H", 0.6276, 0.6276, 0.6276], ["H", -0.6276, -0.6276, 0.6276],
      ["H", 0.6276, -0.6276, -0.6276], ["H", -0.6276, 0.6276, -0.6276]], bonds: [[0, 1, 1], [0, 2, 1], [0, 3, 1], [0, 4, 1]] },
    { name: "O2", say: "oxygen", h: 0, atoms: [["O", -0.6038, 0, 0], ["O", 0.6038, 0, 0]], bonds: [[0, 1, 2]] },
    { name: "CO2", say: "dioxide", h: -393.51, atoms: [["O", 1.1621, 0, 0], ["C", 0, 0, 0], ["O", -1.1621, 0, 0]], bonds: [[0, 1, 2], [1, 2, 2]] },
    { name: "H2O", say: "water", h: -241.82, atoms: [["O", 0, 0.1173, 0], ["H", -0.7572, -0.4692, 0], ["H", 0.7572, -0.4692, 0]],
      bonds: [[0, 1, 1], [0, 2, 1]] }];

  function price(m) {
    var whole = m.atoms.reduce(function (s, a) { return s + ATOM[a[0]]; }, 0) - m.h;
    var pairs = m.bonds.reduce(function (s, b) { return s + b[2]; }, 0);
    return { whole: Math.round(100 * whole) / 100, pairs: pairs, each: whole / pairs };
  }
  function name(s) { return s.replace(/(\d)/g, '<tspan dy="3" font-size="8">$1</tspan><tspan dy="-3">\u200b</tspan>'); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var m = LIST[v.pick - 1], p = price(m);
      return { pairs: p.pairs, whole: p.whole, each: Math.round(p.each * 1e6) / 1e6, say: m.say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>',
        S.paint(S.molecule(LIST[v.pick - 1], { turn: v.turn, tilt: v.tilt, cx: 115, cy: 112, scale: 62 }, t.f2))];
      LIST.forEach(function (k, i) {
        var x = 250 + 48 * i, p = price(k), h = 0.33 * p.each, colour = i < 2 ? IN : OUT, on = i === v.pick - 1;
        out.push('<rect x="' + (x - 16) + '" y="' + (196 - h).toFixed(1) + '" width="32" height="' + h.toFixed(1) + '" fill="' + colour + '" fill-opacity="' + (on ? 0.85 : 0.25) + '"/>',
          '<text class="lab" x="' + x + '" y="' + (190 - h).toFixed(1) + '" text-anchor="middle">' + p.each.toFixed(1) + "</text>",
          '<text class="lab" x="' + x + '" y="212" text-anchor="middle"' + (on ? ' font-weight="bold"' : "") + ">" + name(k.name) + "</text>");
      });
      out.push('<line x1="226" y1="196" x2="418" y2="196" stroke="currentColor" stroke-width="1"/>');
      return decimals(out.join(""), t);
    },
  };
})());
