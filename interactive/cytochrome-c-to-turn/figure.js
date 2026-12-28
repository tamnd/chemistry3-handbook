/* B2, chapter 10: cytochrome c with its haem, to turn. See figure.yaml. */
chbFigure("cytochrome-c-to-turn", (function () {
  var S = chbSpace, W = 420, H = 390, SCALE = 9.4, HEX = "#B45309", IRON = "#C2570C", QUIET = "#6B7280", EDGE = "#B91C1C";
  // the places in 1HRC in ångström, around the middle of the thread: the atoms of the haem, its two holders, and the CA of the 104 amino acids
  var HAEM = "FE 1.2 -3.2 4.2; CHA 4.5 -3.1 3.1; CHB 0.3 -1.5 1.5; CHC -2 -3.9 5.1; CHD 2.3 -4.1 7.3; NA 2.2 -2.4 2.7; C1A 3.5 -2.5 2.3; C2A 3.7 -2 0.9; C3A 2.5 -1.6 0.5; C4A 1.6 " +
    "-1.8 1.6; CMA 1.9 -0.9 -0.8; CAA 5 -2 0.2; CBA 5.6 -0.5 0.3; CGA 6.9 -0.3 -0.5; O1A 7.6 0.7 0; O2A 7.1 -1 -1.5; NB -0.5 -2.8 3.5; C1B -0.8 -2 2.3; C2B -2.2 -1.8 2.1; " +
    "C3B -2.8 -2.5 3.1; C4B -1.8 -3.1 4; CMB -2.8 -1 1; CAB -4.3 -2.7 3.3; CBB -5.1 -3.7 2.4; NC 0.3 -3.9 5.9; C1C -1.1 -4.2 6.1; C2C -1.3 -4.6 7.4; C3C -0.1 -4.7 8; C4C " +
    "0.9 -4.2 7.1; CMC -2.7 -4.9 8; CAC 0.2 -5 9.5; CBC -0.6 -6.2 10.2; ND 3 -3.5 5.1; C1D 3.2 -3.9 6.3; C2D 4.7 -4.1 6.5; C3D 5.3 -3.9 5.4; C4D 4.2 -3.5 4.4; CMD 5.3 " +
    "-4.6 7.9; CAD 6.8 -3.9 5; CBD 7.1 -5.4 4.7; CGD 8.5 -5.7 4.4; O1D 9.4 -4.8 4.3; O2D 8.7 -6.9 4.2";
  var HOLD = "HIS18 CA 0.1 2.3 7.7; HIS18 CB -0.2 1.9 6.2; HIS18 CG 0.5 0.7 5.8; HIS18 ND1 1.8 0.7 5.4; HIS18 CD2 0.1 -0.5 5.5; HIS18 CE1 2.2 -0.5 5; HIS18 NE2 1.1 -1.3 5; MET80 " +
    "CA 3.5 -7.7 5.8; MET80 CB 3.3 -6.9 4.6; MET80 CG 1.8 -6.5 4.5; MET80 SD 1.5 -5.2 3.2; MET80 CE -0.1 -5.8 2.5";
  var CHAIN = ("-12.5,3.9,-8.8,-14.7,4.8,-5.9,-12.3,6.9,-3.9,-14.7,7,-0.9,-15.5,3.3,-1.1,-11.7,2.9,-1.2,-11.2,5,2,-13.4,2.7,4,-11.5,-0.4,2.9,-8.3,1.4,3.9,-9.5,2.4,7.4,-10.7,-1." +
    "1,7.9,-7.9,-3.2,6.6,-4.7,-1.1,6.3,-4.9,1.7,8.8,-3.7,-0.6,11.6,-0.2,-0.7,10.2,0.1,2.3,7.7,-0.1,6,7.3,-0.7,7.8,3.9,-0.1,11.4,4.8,3,13.6,4.1,5.6,13.1,6.8,3.1,10.7," +
    "8.6,4.8,8,10.8,5.9,4.5,10.1,3.8,2.1,12.1,4.3,-1.7,11.9,4.3,-1,8.1,5.7,2.1,6.4,4,5.4,5.7,2.8,5.4,2.1,3,9,0.9,4.5,8.9,-2.6,4.1,5.2,-3.4,3,5.5,-7.1,5.9,5.7,-9.5,8." +
    "4,4.6,-6.9,10.2,1.3,-6.6,9.7,-1.2,-3.9,11.2,-0.7,-0.4,11.8,3.1,-0.8,10.1,4.8,2.2,13,6.6,3.8,13.4,5.7,7.5,11.6,2.3,7.4,13.7,-0.9,7.6,12.3,-3.3,5,12.9,-6.9,4.4,15" +
    ".5,-7.5,1.7,12.7,-9.2,-0.3,10.7,-6,-0.3,13.8,-3.9,-1.1,14.9,-6.1,-3.9,11.5,-6.9,-5.6,12.5,-4.2,-8.1,9.3,-3.3,-9.8,7.6,0.2,-9.9,4.3,0.7,-8,1.4,1.5,-10.3,-2.3,0.3" +
    ",-10.5,-1.2,-2.9,-12.1,1.6,-4,-9.8,-0.7,-3,-6.8,-3.6,-5,-8.2,-1.6,-8.3,-8.3,0.2,-7.6,-5,-2.9,-6.7,-3,-4.5,-10,-4,-1.8,-12,-2.3,1.1,-10,-0.8,3.2,-13,0.3,2.9,-14." +
    "5,-3.2,4.2,-11.4,-4.8,6.9,-10.6,-2.1,8.1,-13.9,-0.7,9.6,-13.3,2.6,7.6,-10,3.1,7,-9.1,6.8,3.5,-7.7,5.8,1.1,-10.4,7.2,-2.2,-9.7,5.5,-4.3,-12.2,3.6,-5.1,-9.9,0.6,-" +
    "8.3,-8.6,-1,-10.1,-11.3,-2.9,-12.6,-9.3,-5,-11.3,-7.2,-7.9,-13.6,-4.2,-7.4,-12.4,-3.9,-3.8,-8.8,-3.8,-5,-9.8,-1.2,-7.6,-11.6,1,-5.1,-8.6,0.9,-2.7,-6.1,1.8,-5.5," +
    "-8.2,4.8,-6.5,-8.3,6,-2.8,-4.5,5.4,-2.5,-3.6,7.3,-5.7,-5.5,10.2,-4.3,-4.3,10.1,-0.7,-0.7,9.1,-1.3,0.2,11.9,-3.7,-1.8,14.5,-1.6").split(",").map(Number);
  var haem = {}, hold = {}, bonds = [], grips = [], dots = [], n = CHAIN.length / 3, k;
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }
  function pairs(set, list) {
    Object.keys(set).forEach(function (a, i, all) {
      all.slice(i + 1).forEach(function (b) { if (a !== "FE" && b !== "FE" && far(set[a], set[b]) < 1.95) list.push([a, b]); });
    });
  }
  HAEM.split("; ").forEach(function (s) { var w = s.split(" "); haem[w[0]] = w.slice(1).map(Number); });
  HOLD.split("; ").forEach(function (s) { var w = s.split(" "); hold[w[0] + " " + w[1]] = w.slice(2).map(Number); });
  pairs(haem, bonds);
  pairs(hold, grips);
  // a smooth line through the 104 places
  function place(i) { i = Math.max(0, Math.min(n - 1, i)); return CHAIN.slice(3 * i, 3 * i + 3); }
  function between(i, t) {
    var a = place(i - 1), p = place(i), q = place(i + 1), b = place(i + 2);
    return p.map(function (v, j) { return 0.5 * (2 * v + (q[j] - a[j]) * t + (2 * a[j] - 5 * v + 4 * q[j] - b[j]) * t * t + (3 * v - a[j] - 3 * q[j] + b[j]) * t * t * t); });
  }
  for (k = 0; k < n - 1; k++) [0, 1 / 3, 2 / 3].forEach(function (t) { dots.push(between(k, t)); });
  dots.push(place(n - 1));
  // the way from the iron to the outermost atom of the bare edge
  var way = haem.CBC.map(function (v, j) { return (v - haem.FE[j]) / far(haem.CBC, haem.FE); });
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var z = Math.max(-1, Math.min(1, S.view(way, v.turn, v.tilt)[2])), angle = Math.acos(z) * 180 / Math.PI;
      return { angle: angle, say: angle <= 40 ? "front" : angle < 100 ? "side" : "behind" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", names = "", taken = [];
      function at(p) { var q = S.view(p, v.turn, v.tilt); return { x: W / 2 + SCALE * q[0], y: H / 2 - SCALE * q[1], z: q[2] }; }
      function line(a, b, width, how) {
        return '<line x1="' + t.f2(a.x) + '" y1="' + t.f2(a.y) + '" x2="' + t.f2(b.x) + '" y2="' + t.f2(b.y) + '" style="stroke-linecap:round;stroke-width:' + width + ";" + how + '"/>';
      }
      function pale(z) { return t.f2(Math.max(0.3, Math.min(1, 0.72 + z / 40))); }
      dots.slice(1).forEach(function (q, i) {
        var a = at(dots[i]), b = at(q), z = (a.z + b.z) / 2;
        out.push({ z: z, svg: line(a, b, 5, "stroke-linecap:butt;stroke:" + QUIET + ";stroke-opacity:" + t.f2(Math.max(0.12, Math.min(0.7, 0.4 + z / 45)))) });
      });
      bonds.forEach(function (b) { var p = at(haem[b[0]]), q = at(haem[b[1]]), z = (p.z + q.z) / 2; out.push({ z: z, svg: line(p, q, 4.2, ink("stroke", HEX) + ";stroke-opacity:" + pale(z)) }); });
      grips.forEach(function (b) {
        if (b[0].slice(0, 5) !== b[1].slice(0, 5)) return;
        var p = at(hold[b[0]]), q = at(hold[b[1]]), z = (p.z + q.z) / 2;
        out.push({ z: z, svg: line(p, q, 3, "stroke:" + QUIET + ";stroke-opacity:" + pale(z)) });
      });
      function disc(p, r, hex) { p = at(p); out.push({ z: p.z + 0.4, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + r + '" style="stroke:none;fill:' + hex + ";fill-opacity:" + pale(p.z) + '"/>' }); }
      disc(haem.FE, 8, IRON);
      disc(hold["HIS18 NE2"], 4, S.COLOURS.N[0]);
      disc(hold["MET80 SD"], 5, S.COLOURS.S[0]);
      var e = at(haem.CBC);
      function word(p, s, hex, lift) {
        var w = 6.6 * s.length, x = Math.max(6 + w / 2, Math.min(W - 6 - w / 2, p.x)), y0 = Math.max(16, Math.min(H - 8, p.y - lift)), i, y;
        for (i = 0; i < 24; i++) {
          y = y0 + (i % 2 ? 1 : -1) * 7 * Math.ceil(i / 2);
          if (y >= 14 && y <= H - 6 && !taken.some(function (b) { return Math.abs(b[0] - x) < (b[2] + w) / 2 + 2 && Math.abs(b[1] - y) < 13; })) break;
        }
        taken.push([x, y, w]);
        names += '<text class="lab" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '" style="' + ink("fill", hex) + ';paint-order:stroke;stroke:var(--paper, #fff);stroke-width:3px">' + s + "</text>";
      }
      word(e, vi ? "mép để trần" : "the bare edge", EDGE, -30);
      word(at(haem.FE), "Fe", IRON, 14);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out) +
        '<circle cx="' + t.f2(e.x) + '" cy="' + t.f2(e.y) + '" r="14" style="fill:none;' + ink("stroke", EDGE) + ";stroke-width:2" + (m.say === "behind" ? ";stroke-dasharray:3 4" : "") + '"/>' + names;
    }
  };
})());
