/* F4, chapter 4: platinum with two chlorines and two ammonia molecules on a square, to turn. The places follow
   figs/F4/f4-04-square-model.py, with the four corners at 45, 135, 225 and 315 degrees on the sheet from above. */
chbFigure("square-model", (function () {
  var S = chbSpace, W = 440, H = 230, PTCL = 2.33, PTN = 2.05, NH = 1.01, OUT = (180 - 109.5) * Math.PI / 180;
  var WAYS = [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]];   // the corners of the two chlorines
  var CL = "#5DB77D", N = "#0353C9", PT = "#CBD2DA";
  S.COLOURS.Pt = [PT, "#1F2328"];

  // The way from platinum to corner k. On the sheet from above x goes right and -z goes up.
  function corner(k) { var a = (45 + 90 * k) * Math.PI / 180; return [Math.cos(a), 0, -Math.sin(a)]; }
  function build(way) {
    var atoms = [["Pt", 0, 0, 0]], bonds = [];
    for (var k = 0; k < 4; k++) {
      var chlorine = WAYS[way].indexOf(k) >= 0, u = corner(k), d = chlorine ? PTCL : PTN, here = atoms.length;
      atoms.push([chlorine ? "Cl" : "N", d * u[0], 0, d * u[2]]);
      bonds.push([0, here, 1]);
      for (var h = 0; !chlorine && h < 3; h++) {
        var b = (90 + 120 * h) * Math.PI / 180, r = NH * Math.sin(OUT), far = d + NH * Math.cos(OUT);
        atoms.push(["H", far * u[0] - r * Math.cos(b) * u[2], r * Math.sin(b), far * u[2] + r * Math.cos(b) * u[0]]);
        bonds.push([here, atoms.length - 1, 1]);
      }
    }
    return { atoms: atoms, bonds: bonds };
  }
  var MODELS = WAYS.map(function (w, i) { return build(i); });

  // The square that the eye sees from above, or from below when the tilt is negative.
  function seen(v) {
    var on = WAYS[v.way - 1].map(function (k) {
      var q = S.view(corner(k), v.turn, v.tilt < 0 ? -90 : 90), a = Math.atan2(q[1], q[0]) * 180 / Math.PI;
      return (Math.round((a - 45) / 90 + 1e-6) + 4) % 4;
    });
    for (var i = 0; i < 6; i++) if (WAYS[i].indexOf(on[0]) >= 0 && WAYS[i].indexOf(on[1]) >= 0) return i + 1;
    return 0;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var two = WAYS[v.way - 1].map(corner), a = Math.acos(Math.max(-1, Math.min(1, two[0][0] * two[1][0] + two[0][2] * two[1][2])));
      var say = Math.abs(v.tilt) <= 5 ? "edge" : v.tilt < 0 ? "below" : v.way > 4 ? "trans" : "cis";
      return { angle: Math.round(a * 180e6 / Math.PI) / 1e6, now: seen(v), say: say };
    },
    draw: function (v, m, t) {
      var o = { turn: v.turn, tilt: v.tilt, cx: 125, cy: H / 2, scale: 35 };
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', S.paint(S.molecule(MODELS[v.way - 1], o, t.f2)),
        '<text class="lab it" x="257" y="34">cis</text><text class="lab it" x="257" y="136">trans</text>'];
      WAYS.forEach(function (w, i) {
        var x = 257 + 46 * (i % 4), y = i < 4 ? 42 : 144, on = i + 1 === m.now;
        out.push('<rect x="' + x + '" y="' + y + '" width="38" height="38" rx="3" ' + (on ? 'class="soft" style="stroke-width:2"' : 'class="muted"') + "/>");
        for (var k = 0; k < 4; k++) {
          var u = corner(k), cx = x + 19 + 15 * u[0], cy = y + 19 + 15 * u[2];
          out.push(S.line([x + 19, y + 19], [cx, cy], "level", t.f2),
            '<circle cx="' + t.f2(cx) + '" cy="' + t.f2(cy) + '" r="5" stroke="#1a1a1a" stroke-width="0.7" fill="' + (w.indexOf(k) >= 0 ? CL : N) + '"/>');
        }
        out.push('<circle cx="' + (x + 19) + '" cy="' + (y + 19) + '" r="4" stroke="#1a1a1a" stroke-width="0.7" fill="' + PT + '"/>',
          '<text class="num" x="' + (x + 19) + '" y="' + (y + 52) + '" text-anchor="middle">' + (i + 1) + "</text>");
      });
      return out.join("");
    },
  };
})());
