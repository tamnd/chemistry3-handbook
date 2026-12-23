/* P3, chapter 3: the steel vessel in its bucket of water, cut through the middle, to turn and to put together. The front half is
   taken away. The sizes and the order of drawing are those of figs/P3/p3-03-bomb-3d.py. See figure.yaml. */
chbFigure("p3-bomb", (function () {
  var W = 440, H = 330, S = 54, CX = 205, CY = 172, MID = 2;
  var RB = 1.7, BT = 0.08, HB = 3.3, HW = 3.0, RV = 0.85, RI = 0.62, V0 = 0.22, I0 = 0.46, I1 = 2.12, V1 = 2.42, RL = 0.96, RN = RB - BT;
  var STEEL = "#B4BBC4", LID = "#8D939E", TIN = "#5B6472", WATER = "#BFD9F2", WIRE = "#B45309", HEAT = "#BE123C", INK = "#1a1a1a";
  var EACH = 4.181, CAPS = [0, 276.4 * EACH, 276.4 * EACH + 3094 * EACH, 14306], SAY = ["sample", "vessel", "water", "all"];

  function grey(light) { var k = Math.round(255 * light); return "rgb(" + k + "," + k + "," + Math.min(255, k + 6) + ")"; }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) { return { cap: CAPS[v.parts - 1], say: SAY[v.parts - 1] }; },
    draw: function (v, m, t) {
      var a = v.turn * Math.PI / 180, b = v.tilt * Math.PI / 180, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', vi = t.lang === "vi";
      function at(x, y, z) {
        var d = (z || 0) * Math.cos(a) - x * Math.sin(a);
        return [CX + S * (x * Math.cos(a) + (z || 0) * Math.sin(a)), CY - S * ((y - MID) * Math.cos(b) - d * Math.sin(b))];
      }
      function list(pts) { return pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(p[1]); }).join(" "); }
      function face(pts, fill, stroke) {
        out += '<polygon points="' + list(pts.map(function (p) { return at(p[0], p[1], p[2]); })) + '" fill="' + fill + '" stroke="' + (stroke || fill) + '" stroke-width="' + (stroke ? 1 : 0.6) + '"/>';
      }
      function flat(x0, y0, x1, y1, fill, stroke) { face([[x0, y0, 0], [x1, y0, 0], [x1, y1, 0], [x0, y1, 0]], fill, stroke); }
      function wire(pts, colour, width) {
        out += '<polyline points="' + list(pts.map(function (p) { return at(p[0], p[1], 0); })) + '" fill="none" stroke="' + colour + '" stroke-width="' + width + '" stroke-linejoin="round"/>';
      }
      function disc(r, y) {
        var p = [], k;
        for (k = 0; k <= 40; k++) p.push([r * Math.cos(Math.PI * k / 40), y, -r * Math.sin(Math.PI * k / 40)]);
        return p;
      }
      /* the facets of the back half of a tube: those that show their inner side, or those that show their outer side */
      function shell(r, y0, y1, inside, light) {
        for (var k = 0; k < 30; k++) {
          var p = Math.PI * k / 30, q = Math.PI * (k + 1) / 30, s = Math.sin((p + q) / 2 + a);
          if ((s > 0) !== inside) continue;
          face([[p, y0], [q, y0], [q, y1], [p, y1]].map(function (e) { return [r * Math.cos(e[0]), e[1], -r * Math.sin(e[0])]; }), grey(light + 0.17 * Math.abs(s)));
        }
      }
      if (v.parts > 2) {
        shell(RN, 0, HB, true, 0.74);
        face(disc(RN, HW), "#A6CAEC", "#5B8FC2");
      }
      if (v.parts > 1) {
        shell(RI, I0, I1, true, 0.78);
        face(disc(RI, I0), "#C4CAD1");
        if (v.parts === 2) {
          shell(RV, V0, I1, false, 0.62);
          shell(RL, I1, V1, false, 0.5);
        }
        face(disc(RL, V1), v.parts > 2 ? "#8FAAC8" : LID);
      }
      if (v.parts > 2) {
        shell(RB, 0, HB, false, 0.62);
        flat(-RN, BT, RN, HW, WATER);
        flat(-RB, 0, RB, BT, TIN);
        flat(-RB, 0, -RN, HB, TIN);
        flat(RN, 0, RB, HB, TIN);
      }
      if (v.parts > 1) {
        flat(-RV, V0, RV, I1, STEEL, INK);
        flat(-RI, I0, RI, I1, v.parts > 2 ? "#E9F0F7" : "#EEF1F5", INK);
        flat(-RL, I1, RL, V1, LID, INK);
        flat(0.5, V1, 0.74, V1 + 0.3, LID, INK);
      }
      if (v.parts > 2) {
        out += '<polyline points="' + list(disc(RB, HB).map(function (p) { return at(p[0], p[1], p[2]); })) + '" fill="none" stroke="' + INK + '" stroke-width="1.2"/>';
        wire([[-RB, HB], [-RB, 0], [RB, 0], [RB, HB]], INK, 1.3);
      }
      var top = v.parts > 2 ? 3.95 : 2.9;
      wire([[-0.18, top], [-0.18, 1.05], [-0.05, 0.86], [0.05, 0.86], [0.18, 1.05], [0.18, top]], WIRE, 2);
      wire([[-0.28, 0.9], [-0.2, 0.66], [0.2, 0.66], [0.28, 0.9]], INK, 2.2);
      flat(-0.16, 0.68, 0.16, 0.84, "#FFFFFF", INK);
      if (v.parts > 3) {
        wire([[-1.28, 0.55], [-1.28, 4]], INK, 2.6);
        [0.55, 1.7].forEach(function (y) { wire([[-1.5, y - 0.06], [-1.06, y + 0.06]], INK, 3.6); });
        wire([[1.25, 0.7], [1.25, 4.1]], INK, 6);
        wire([[1.25, 0.72], [1.25, 4.07]], "#FFFFFF", 4);
        wire([[1.25, 0.7], [1.25, 2.9]], HEAT, 2.8);
        var q = at(1.25, 0.65, 0);
        out += '<circle cx="' + t.f2(q[0]) + '" cy="' + t.f2(q[1]) + '" r="5.5" fill="' + HEAT + '" stroke="' + INK + '"/>';
      }
      var words = vi ? ["mẫu", "bình thép", "nước", "thùng, que khuấy, nhiệt kế"] : ["sample", "steel vessel", "water", "bucket, stirrer, thermometer"];
      return out + '<text class="num" x="' + W / 2 + '" y="' + (H - 8) + '" text-anchor="middle">' + words.slice(0, v.parts).join(" + ") + "</text>";
    },
  };
})());
