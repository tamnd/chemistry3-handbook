/* O2, chapter 4: pyruvate lies flat, and a hydride comes from above or from below. In a flask both sides are open; in the enzyme the ring of NADH lies above,
   and the wall is below. The still pictures are figs/O2/o2-04-lactate-one-hand.py and figs/O2/o2-04-hydride-from-one-side.py. The places of the atoms are those
   of structures/pyruvate.yaml, turned so that from above the way O, COO, CH3 is clockwise: a hydride from above makes L-lactate. */
chbFigure("hydride-from-one-side", (function () {
  var S = chbSpace, W = 460, H = 254, L = "#1D4ED8", D = "#B45309";
  var PYRUVATE = { atoms: [["C", -0.814, 0, -1.26], ["C", 0, 0, 0], ["O", 1.233, 0, 0], ["C", -0.74, 0, 1.342], ["O", -2.011, 0, 1.254], ["O", -0.052, 0, 2.41], ["H", -1.437, 0.897, -1.298], ["H", -1.437, -0.897, -1.298], ["H", -0.146, 0, -2.126]],
    bonds: [[0, 1, 1], [1, 2, 2], [1, 3, 1], [3, 4, 2], [3, 5, 1], [0, 6, 1], [0, 7, 1], [0, 8, 1]] };
  // The side of each molecule in the flask, U from above and D from below: a list made once, with twelve of each.
  var SIDES = "UDDUUDUDUUDUDDUDDUUUDDUD";
  function hands(v) {
    var n = Math.round(v.n), out = [];
    for (var k = 0; k < n; k++) out.push(Math.round(v.place) === 2 || SIDES.charAt(k) === "U" ? "L" : "D");
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var all = hands(v), left = all.filter(function (x) { return x === "L"; }).length;
      return { l: left, d: all.length - left, say: Math.round(v.place) === 2 ? "enzyme" : all.length < 24 ? "few" : "flask" };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 150, cy: 122, scale: 30 }, vi = t.lang === "vi", enzyme = Math.round(v.place) === 2;
      var all = S.molecule(PYRUVATE, o, t.f2);
      function at(p) { return S.place(p, o); }
      function text(x, y, s, anchor, size, colour) {
        return '<text class="lab" x="' + t.f2(x) + '" y="' + t.f2(y) + '" text-anchor="' + anchor + '" style="font-size:' + size + "px" + (colour ? ";fill:" + colour : "") + '">' + s + "</text>";
      }
      function plate(y, colour, words) {
        var c = [[-1.9, y, -1.3], [1.9, y, -1.3], [1.9, y, 1.3], [-1.9, y, 1.3]].map(at), z = at([0, y, 0]);
        all.push({ z: z.z, svg: '<path d="M' + c.map(function (q) { return t.f2(q.x) + " " + t.f2(q.y); }).join("L") + 'Z" fill="' + colour + '" fill-opacity="' + (Math.abs(v.tilt) <= 60 ? 0.22 : 0.08) + '" stroke="' + colour + '" stroke-width="1.2"/>' });
        if (Math.abs(v.tilt) <= 60) all.push({ z: 98, svg: text(150, y > 0 ? 16 : 244, words, "middle", 13, colour) });
      }
      function hydride(s) {
        var a = at([0, 2.1 * s, 0]), b = at([0, 0.75 * s, 0]), d = Math.hypot(b.x - a.x, b.y - a.y), u = d > 1 ? [(b.x - a.x) / d, (b.y - a.y) / d] : [0, 0];
        if (d > 14) {
          var from = [a.x + 11 * u[0], a.y + 11 * u[1]];
          all.push({ z: b.z, svg: '<path fill="none" stroke="' + L + '" stroke-width="1.8" d="M' + t.f2(from[0]) + " " + t.f2(from[1]) + "L" + t.f2(b.x) + " " + t.f2(b.y) +
            "M" + t.f2(b.x - 7 * u[0] - 4 * u[1]) + " " + t.f2(b.y - 7 * u[1] + 4 * u[0]) + "L" + t.f2(b.x) + " " + t.f2(b.y) + "L" + t.f2(b.x - 7 * u[0] + 4 * u[1]) + " " + t.f2(b.y - 7 * u[1] - 4 * u[0]) + '"/>' });
        }
        all.push({ z: a.z, svg: '<circle cx="' + t.f2(a.x) + '" cy="' + t.f2(a.y) + '" r="10" fill="#DDE5FB" stroke="' + L + '" stroke-width="1.2"/>' +
          '<text x="' + t.f2(a.x) + '" y="' + t.f2(a.y + 4) + '" text-anchor="middle" font-size="12" fill="' + L + '">H⁻</text>' });
      }
      hydride(1);
      if (enzyme) {
        plate(2.75, L, vi ? "vòng của NADH" : "ring of NADH");
        plate(-2.0, "#0F766E", vi ? "thành của enzyme" : "wall of the enzyme");
      } else hydride(-1);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(all);
      out += text(382, 34, enzyme ? (vi ? "trong enzyme" : "in the enzyme") : vi ? "trong bình" : "in a flask", "middle", 14);
      hands(v).forEach(function (h, k) {
        var x = 322 + 24 * (k % 6), y = 62 + 26 * Math.floor(k / 6), c = h === "L" ? L : D;
        out += '<rect x="' + (x - 10) + '" y="' + (y - 11) + '" width="20" height="22" rx="4" fill="' + c + '" fill-opacity="' + (h === "L" ? "0.16" : "0.3") + '" stroke="' + c + '"/>' + text(x, y + 5, h, "middle", 13);
      });
      out += text(382, 184, "L-lactate: " + m.l, "middle", 14) + text(382, 204, "D-lactate: " + m.d, "middle", 14);
      return out;
    },
  };
})());
