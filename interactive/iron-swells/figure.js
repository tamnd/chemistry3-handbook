/* I2, chapter 6: one molecule with iron(II) that grows when its electrons spread out. See figure.yaml. */
chbFigure("iron-swells", (function () {
  var S = chbSpace, W = 440, H = 374, CX = 220, CY = 176, SCALE = 27.5;                // pixels for 100 pm
  // letter, place in pm with high spin, place with low spin; the other half has -x, y, -z
  var HALF = [
    ["N", [55, 141, -144], [36, 136, -133]], ["C", [-114, 211, 216], [-88, 215, 202]], ["S", [-196, 308, 318], [-161, 325, 299]],
    ["N", [-2, -159, 155], [-15, -137, 142]], ["N", [213, -42, 39], [194, -15, 44]], ["C", [-235, -143, -128], [-220, -113, -135]],
    ["C", [-318, 15, 19], [-299, 49, 9]], ["C", [-450, -22, -8], [-431, 17, -25]], ["C", [-474, -124, -99], [-458, -81, -117]],
    ["C", [-364, -188, -161], [-349, -150, -176]], ["C", [-380, -296, -254], [-363, -255, -274]], ["C", [-272, -353, -314], [-254, -314, -328]],
    ["C", [-139, -308, -283], [-121, -277, -289]], ["C", [-120, -204, -190], [-105, -178, -190]], ["C", [-24, -364, -343], [-4, -335, -341]],
    ["C", [99, -314, -310], [118, -290, -296]], ["C", [108, -211, -215], [124, -192, -196]]];
  var HUE = { Fe: ["#B45309", "#E3B690", "#F3E1D3"], N: ["#1D4ED8", "#8DA9EF", "#DCE5FB"], C: ["#475569", "#A3AFBF", "#E3E7EC"], S: ["#A16207", "#D9BE86", "#F2E8D2"] };
  var SIZE = { Fe: 13, N: 7, C: 5.5, S: 8 };
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function atoms(share) {
    var one = HALF.map(function (a) { return [a[0], a[1].map(function (h, k) { return (a[2][k] + share * (h - a[2][k])) / 100; })]; });
    return [["Fe", [0, 0, 0]]].concat(one, one.map(function (a) { return [a[0], [-a[1][0], a[1][1], -a[1][2]]]; }));
  }
  function far(p, q) { return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); }

  return {
    view: "0 0 " + W + " " + H,
    drag: { x: "turn", y: "tilt" },
    model: function (v) {
      var s = v.share / 100, low = (193.7 + 198 + 199.3) / 3, high = (208.3 + 220.1 + 221.6) / 3;
      return { mean: Math.round(1000 * (low + s * (high - low))) / 1000, single: 4 * s, say: s === 0 ? "low" : s === 1 ? "high" : "mixed" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", o = { turn: v.turn, tilt: v.tilt, cx: CX, cy: CY, scale: SCALE }, held = atoms(v.share / 100), out = [], i, j;
      var at = held.map(function (a) { return S.place(a[1], o); });
      function stick(p, q, z, hue, wide, dash) {
        out.push({ z: z, svg: '<line x1="' + t.f2(p.x) + '" y1="' + t.f2(p.y) + '" x2="' + t.f2(q.x) + '" y2="' + t.f2(q.y) + '" stroke="' + hue + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="3 3"' : "") + "/>" });
      }
      for (i = 0; i < held.length; i += 1) for (j = 0; j < i; j += 1) {
        if (far(held[i][1], held[j][1]) > (j ? 1.72 : 2.35)) continue;
        stick(at[i], at[j], (at[i].z + at[j].z) / 2 - 0.08, j ? "#64748B" : HUE.Fe[0], j ? 2.4 : 4.5);
      }
      held.forEach(function (a, k) {
        var hue = HUE[a[0]], back = at[k].z < -0.9;
        out.push({ z: at[k].z, svg: '<circle cx="' + t.f2(at[k].x) + '" cy="' + t.f2(at[k].y) + '" r="' + t.f2(SIZE[a[0]] * at[k].f) + '" fill="' + hue[back ? 2 : 1] + '" stroke="' + hue[0] + '" stroke-width="1.5"/>' });
      });
      if (v.share > 0) atoms(0).forEach(function (a) {                                // where the nitrogen atoms sit with low spin
        if (a[0] !== "N" || far(a[1], [0, 0, 0]) > 2.35) return;
        var p = S.place(a[1], o);
        out.push({ z: 50, svg: '<circle cx="' + t.f2(p.x) + '" cy="' + t.f2(p.y) + '" r="' + t.f2(7 * p.f) + '" fill="none" stroke="var(--ink, #1a1a1a)" stroke-width="1.3" stroke-dasharray="2.5 2.5"/>' });
      });
      [["Fe", 34, vi ? "sắt" : "iron"], ["N", 128, vi ? "nitơ" : "nitrogen"], ["C", 242, vi ? "cacbon" : "carbon"], ["S", 346, vi ? "lưu huỳnh" : "sulfur"]].forEach(function (k) {
        out.push({ z: 60, svg: '<circle cx="' + k[1] + '" cy="359" r="' + Math.min(9, SIZE[k[0]]) + '" fill="' + HUE[k[0]][1] + '" stroke="' + HUE[k[0]][0] + '" stroke-width="1.5"/>' + word(k[1] + 14, 363, k[2], "start") });
      });
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + S.paint(out);
    },
  };
})());
