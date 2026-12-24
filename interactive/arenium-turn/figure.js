/* O2, chapter 10: the ion of benzene with one more hydrogen atom, from all sides. The still twin is figs/O2/o2-10-arenium-turn.py. The ring is regular
   with sides of 1.40 angstroms, chosen for the drawing. */
chbFigure("arenium-turn", (function () {
  var S = chbSpace, W = 420, H = 250, D = Math.PI / 180, R = 1.40, CH = 1.09, BLUE = "#1D4ED8";
  function at(k, r) { return [r * Math.cos(60 * k * D), 0, r * Math.sin(60 * k * D)]; }
  var MOL = { atoms: [], bonds: [] };
  for (var k = 0; k < 6; k++) { MOL.atoms.push(["C"].concat(at(k, R))); MOL.bonds.push([k, (k + 1) % 6, 1]); }
  [0.90, -0.90].forEach(function (y) { MOL.bonds.push([0, MOL.atoms.length, 1]); MOL.atoms.push(["H", R + 0.62, y, 0]); });
  for (k = 1; k < 6; k++) { MOL.bonds.push([k, MOL.atoms.length, 1]); MOL.atoms.push(["H"].concat(at(k, R + CH))); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var b = v.tilt * D, open = 100 * Math.abs(Math.sin(b)), gap = 100 * Math.abs(Math.cos(b)), near = S.view([1, 0, 0], v.turn, v.tilt)[2];
      return { open: open, gap: gap, say: open > 90 ? "face" : open > 20 ? "between" : near > 0.9 ? "front" : "edge" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 210, cy: 125, scale: 44 }, out = S.molecule(MOL, o, t.f2), top = "", s = "";
      if (m.open > 35) {
        for (var a = 60; a <= 300; a += 6) {
          var p = S.place([0.62 * R * Math.cos(a * D), 0, 0.62 * R * Math.sin(a * D)], o);
          s += (a > 60 ? "L" : "M") + t.f2(p.x) + " " + t.f2(p.y);
        }
        top = '<path d="' + s + '" fill="none" stroke="' + BLUE + '" style="stroke:color-mix(in srgb, ' + BLUE + ' 78%, var(--ink, #1a1a1a))" stroke-width="2" stroke-dasharray="5 4"/>' +
          '<text class="lab" x="210" y="131" text-anchor="middle" fill="' + BLUE + '" style="font-size:18px;fill:color-mix(in srgb, ' + BLUE + ' 78%, var(--ink, #1a1a1a))">+</text>';
      }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) + top;
    },
  };
})());
