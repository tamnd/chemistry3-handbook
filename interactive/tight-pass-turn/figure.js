/* O3, chapter 6: the pass of an SN2 step at a CH3 group, seen from every side. See figure.yaml. */
chbFigure("tight-pass-turn", (function () {
  var S = chbSpace, W = 420, H = 260, NEW = 1.43 + 0.6 * Math.LN2, OLD = 1.94 + 0.6 * Math.LN2, SHIFT = (OLD - NEW) / 2;
  var COMES = "#1D4ED8", GOES = "#B45309", CENTRE = "#0F766E";
  function ball(p, r, fill, letter, ink, t, scale) {
    var q = scale * p.f * r;
    return { z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(q) + '" fill="' + fill + '"/>' +
      '<text class="symbol" x="' + t.f2(p.x) + '" y="' + t.f2(p.y + 0.38 * q) + '" font-size="' + t.f2(1.05 * q) + '" fill="' + ink + '" text-anchor="middle">' + letter + "</text>" };
  }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, g = Math.acos(Math.min(1, Math.abs(Math.sin(a) * Math.cos(b)))) * 180 / Math.PI;
      return { angle: g, say: g < 25 ? "along" : g > 65 ? "side" : "between" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: W / 2, cy: H / 2, scale: 46 }, out = [];
      function at(p) { return S.place([p[0] - SHIFT, p[1], p[2]], o); }
      out.push(ball(at([0, 0, 0]), 0.36, CENTRE, "C", "#FFFFFF", t, o.scale), ball(at([-NEW, 0, 0]), 0.42, COMES, "O", "#FFFFFF", t, o.scale),
        ball(at([OLD, 0, 0]), 0.5, GOES, "Br", "#FFFFFF", t, o.scale));
      function stick(d, from, to, dash) {
        var a = at(d.map(function (x) { return from * x; })), b = at(d.map(function (x) { return to * x; }));
        out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) +
          '" style="stroke-width:3.5;stroke-linecap:butt' + (dash ? ";stroke-dasharray:6 5" : "") + '"/>' });
      }
      [90, 210, 330].forEach(function (a) {
        var d = [0, Math.sin(a * Math.PI / 180), Math.cos(a * Math.PI / 180)];
        out.push(ball(at(d.map(function (x) { return 1.09 * x; })), 0.25, "#FFFFFF", "H", "#1F2328", t, o.scale));
        stick(d, 0.34, 0.85);
      });
      stick([-1, 0, 0], 0.34, NEW - 0.4, true);
      stick([1, 0, 0], 0.34, OLD - 0.48, true);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
