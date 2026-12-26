/* O3, chapter 8: a carbon atom with four neighbours and one with three. The still picture is figs/O3/o3-08-carbon-opens.py. */
chbFigure("kie-opens", (function () {
  var S = chbSpace, W = 450, H = 262, RAD = Math.PI / 180, STIFF = 14, SOFT = 14 * 1350 / 800;
  var LIGHT = "#0F6868", LEAVES = "#B45309", GREY = "#C3C6CC", CENTRE = "#374151";
  function on(lift, around) { return [Math.cos(lift * RAD) * Math.cos(around * RAD), Math.sin(lift * RAD), Math.cos(lift * RAD) * Math.sin(around * RAD)]; }
  function times(d, s) { return [d[0] * s, d[1] * s, d[2] * s]; }

  function molecule(cx, v, rest, most, now, x, t) {
    var o = { turn: v.turn, tilt: v.tilt, cx: cx, cy: 128, scale: 56 }, out = [], arc = [], i;
    var parts = [[on(rest + now, 0), 1.12, "H", LIGHT, "#FFFFFF"], [on(rest, 120), 1.2, "R", GREY, "#1F2328"], [on(rest, 240), 1.2, "R", GREY, "#1F2328"]];
    if (x) parts.push([[0, 1, 0], 1.3, "X", LEAVES, "#FFFFFF"]);
    function ball(at, r, letter, fill, colour) {
      var p = S.place(at, o), q = o.scale * p.f * r;
      out.push({ z: p.z, svg: '<circle class="atom" cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(q) + '" fill="' + fill + '"/><text class="symbol" x="' + t.f2(p.x) +
        '" y="' + t.f2(p.y + 0.36 * q) + '" font-size="' + t.f2(q) + '" fill="' + colour + '" text-anchor="middle">' + letter + "</text>" });
    }
    ball([0, 0, 0], 0.3, x ? "C" : 'C<tspan dy="-4" font-size="80%">+</tspan>', CENTRE, "#FFFFFF");
    parts.forEach(function (p) {
      var a = S.place(times(p[0], 0.28), o), b = S.place(times(p[0], p[1] - 0.24), o);
      ball(times(p[0], p[1]), 0.25, p[2], p[3], p[4]);
      out.push({ z: (a.z + b.z) / 2, svg: '<line class="stick" x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-width:3.5;stroke-linecap:butt"/>' });
    });
    for (i = -10; i <= 10; i++) { var q = S.place(times(on(rest + most * i / 10, 0), 1.5), o); arc.push(t.f2(q.x) + "," + t.f2(q.y)); }
    return '<polyline fill="none" stroke-width="2.2" stroke="' + LIGHT + '" style="stroke:color-mix(in srgb, ' + LIGHT + ' 78%, var(--ink, #1a1a1a))" points="' + arc.join(" ") + '"/>' + S.paint(out);
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { four: STIFF * v.push / 100, three: SOFT * v.push / 100, say: v.push === 0 ? "rest" : v.push > 0 ? "up" : "down" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", lab = function (c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; };
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        molecule(115, v, -19.47, STIFF, m.four, true, t) + molecule(335, v, 0, SOFT, m.three, false, t) +
        lab("lab", 115, 18, vi ? "bốn nhóm: chật" : "four neighbours: crowded") + lab("lab", 335, 18, vi ? "ba nhóm: có chỗ trống" : "three neighbours: room") +
        lab("lab", 115, 250, (vi ? "cứng: 1.350" : "stiff: 1,350") + " cm⁻¹") + lab("lab", 335, 250, (vi ? "mềm: 800" : "soft: 800") + " cm⁻¹");
    },
  };
})());
