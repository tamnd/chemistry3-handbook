/* F4, chapter 4: the violet and the green ion [CoCl2(NH3)4]+. One chlorine sits at the top. The second one takes one of the four
   places of the belt or the bottom, and the reader turns the model beside the two forms, which stand still. */
chbFigure("octahedron-cis-trans", (function () {
  var S = chbSpace, W = 440, H = 270, TURN = 35, TILT = 20;     // the view of the two forms at the right
  var TOP = [0, 1, 0], SPOTS = [[0, 0, 1], [-1, 0, 0], [0, 0, -1], [1, 0, 0], [0, -1, 0]];
  var CL = ["#BFDFCB", "#15803D"], NH3 = ["#C5D7FB", "#2563EB"], CO = ["#CBD2DA", "#1F2328"];
  var VIOLET = "#6D28D9", GREEN = "#15803D";

  function dot(p, q) { return p[0] * q[0] + p[1] * q[1] + p[2] * q[2]; }
  function size(p) { return Math.sqrt(dot(p, p)); }
  function angle(p, q) { return Math.acos(Math.max(-1, Math.min(1, dot(p, q) / size(p) / size(q)))) * 180 / Math.PI; }
  function flat(p, v) { var q = S.view(p, v.turn, v.tilt); return [q[0], q[1], 0]; }

  // The pieces of a model: k is the place of the second chlorine, from 0. Numbers name the places.
  function ion(k, o, t, numbers) {
    var out = [], balls = [];
    function ball(p, r, colour, word) {
      var a = S.place(p, o), px = r * o.scale * a.f, x = t.f2(a.x), y = a.y, f = Math.max(7, 0.62 * px);
      var svg = '<circle cx="' + x + '" cy="' + t.f2(y) + '" r="' + t.f2(px) + '" fill="' + colour[0] + '" stroke="' + colour[1] + '" stroke-width="1.4"/>';
      if (word) {
        svg += '<text x="' + x + '" y="' + t.f2(y + 0.35 * f) + '" font-size="' + t.f2(f) + '" fill="#1F2328" text-anchor="middle">' +
          word + "</text>";
      }
      out.push({ z: a.z, svg: svg });
    }
    ball([0, 0, 0], 0.24, CO, o.scale > 50 ? "Co" : "");
    [TOP].concat(SPOTS).forEach(function (p, i) {
      var chlorine = i === 0 || i - 1 === k, a = S.place(p, o);
      var ends = [0.24, 0.73].map(function (d) { return S.place(p.map(function (x) { return d * x; }), o); });   // from skin to skin
      out.push({ z: a.z / 2, svg: S.line([ends[0].x, ends[0].y], [ends[1].x, ends[1].y], "stick", t.f2) });
      ball(p, 0.27, chlorine ? CL : NH3, o.scale > 50 ? (chlorine ? "Cl" : 'NH<tspan font-size="8" dy="2">3</tspan>') : "");
      if (numbers) balls.push({ x: a.x, y: a.y, z: a.z, r: 0.27 * o.scale * a.f, i: i });
    });
    balls.slice(1).sort(function (b, c) { return c.z - b.z; }).forEach(function (b) {   // the nearest ball gets its number first
      var way = Math.hypot(b.x - o.cx, b.y - o.cy) < 12 ? 45 : Math.atan2(b.y - o.cy, b.x - o.cx) * 180 / Math.PI;
      var spots = [0, 30, -30, 60, -60, 90, -90, 120, -120].map(function (d) {
        var w = (way + d) * Math.PI / 180;
        return { x: b.x + (b.r + 8) * Math.cos(w), y: b.y + (b.r + 8) * Math.sin(w), r: 7 };
      });
      var n = spots.filter(function (q) {
        return balls.every(function (c) { return Math.hypot(q.x - c.x, q.y - c.y) > c.r + 6; });
      })[0];
      if (!n) return;                                            // no clear place: the ball is hidden
      balls.push(n);
      out.push({ z: 9, svg: '<text class="lab" x="' + t.f2(n.x) + '" y="' + t.f2(n.y + 4) + '" text-anchor="middle">' + b.i + "</text>" });
    });
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var second = SPOTS[v.spot - 1], a = angle(TOP, second), p = flat(TOP, v), q = flat(second, v), say = "cis";
      var off = Math.abs((v.turn - TURN - 90 * (v.spot - 1)) % 360);
      if (a > 135) say = size(p) < 0.35 ? "hidden" : "trans";
      else if (Math.min(off, 360 - off) <= 10 && Math.abs(v.tilt - TILT) <= 10) say = "likecis";
      else if (size(p) > 0.4 && size(q) > 0.4 && angle(p, q) > 165) say = "trick";
      return { angle: Math.round(1e6 * a) / 1e6, say: say };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      out.push(S.paint(ion(v.spot - 1, { turn: v.turn, tilt: v.tilt, cx: 142, cy: H / 2, scale: 82 }, t, true)));
      [[0, VIOLET, "cis", vi ? "tím" : "violet"], [4, GREEN, "trans", vi ? "xanh lục" : "green"]].forEach(function (r, i) {
        var y = 6 + 132 * i, on = (m.angle > 135) === (i === 1);
        out.push('<rect x="302" y="' + y + '" width="130" height="126" rx="5" fill="' + r[1] + '" fill-opacity="0.09" stroke="' + r[1] + '" stroke-width="' + (on ? 2.5 : 0.7) + '"/>',
          S.paint(ion(r[0], { turn: TURN, tilt: TILT, cx: 367, cy: y + 53, scale: 34 }, t, false)),
          '<text class="lab" x="367" y="' + (y + 118) + '" text-anchor="middle"><tspan class="it">' + r[2] + "</tspan>, " + r[3] + "</text>");
      });
      return out.join("");
    },
  };
})());
