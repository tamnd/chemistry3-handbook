/* F6, chapter 11: a drop with the charge 92 gets a waist and parts. The reader chooses one part. A drop with the charge Z is drawn
   with a volume in proportion to Z, which is only nearly so. The still picture is f6-11-drop-that-splits. */
chbFigure("drop-that-splits", (function () {
  var BLUE = "#1D4ED8", RED = "#B91C3C", GREY = "#6B7280", CX = 270, CY = 104, R = 66;
  var NAMES = "Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo ? Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd ? Sm".split(" ");
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  function size(z) { return R * Math.pow(z / 92, 1 / 3); }
  return {
    view: "0 0 540 250",
    model: function (v) {
      var a = v.part, b = 92 - a, gap = a === 43 || a === 61 || b === 43 || b === 61;
      return { other: b, sum: a + b, push: a * b, say: v.stage === 0 ? "whole" : v.stage === 1 ? "swing" : v.stage === 2 ? "waist" : a === 56 || b === 56 ? "barium" : a === b ? "equal" : gap ? "nobody" : "other" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="250"/>'], a = v.part, b = m.other, ra = size(a), rb = size(b), k, u, h, x, pts = [], L, xa, xb, w;
      function text(x, y, words, bold, big) { out.push('<text class="lab" style="font-size:' + (big || 12) + "px" + (bold ? ";font-weight:bold" : "") + '" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      function ball(x, r) { out.push('<circle cx="' + t.f2(x) + '" cy="' + CY + '" r="' + t.f2(r) + '" fill="' + BLUE + '" fill-opacity="0.25" stroke-width="2" ' + ink("stroke", BLUE) + "/>"); }
      function arrow(x, x2) { var s = x2 > x ? 1 : -1; out.push('<line x1="' + t.f2(x) + '" y1="' + CY + '" x2="' + t.f2(x2 - 6 * s) + '" y2="' + CY + '" stroke-width="3" ' + ink("stroke", RED) + '/><path d="M' + t.f2(x2) + "," + CY + " l" + (-11 * s) + ",-6 v12 z" + '" ' + ink("fill", RED) + "/>"); }
      if (v.stage === 0) {
        ball(CX, R);
        out.push('<circle cx="110" cy="' + CY + '" r="7" ' + ink("fill", GREY) + '/><line class="line" x1="122" y1="' + CY + '" x2="180" y2="' + CY + '"/><path class="fill-ink" d="M188,' + CY + ' l-10,-5 v10 z"/>');
        text(110, CY - 18, vi ? "neutron" : "a neutron");
      } else if (v.stage < 3) {
        // the outline runs around two balls that move apart: a swing first, then a waist between them
        L = v.stage === 1 ? 0.45 * (ra + rb) : 0.86 * (ra + rb); xa = CX - L * rb / (ra + rb) - (ra - rb) / 2; xb = xa + L;
        w = v.stage === 1 ? 0.92 : 0.42;
        for (k = 0; k <= 160; k++) {
          u = Math.PI * k / 160; x = (xa - ra + xb + rb) / 2 - Math.cos(u) * (L + ra + rb) / 2;
          h = Math.max(x <= xa + ra ? Math.sqrt(Math.max(0, ra * ra - (x - xa) * (x - xa))) : 0, x >= xb - rb ? Math.sqrt(Math.max(0, rb * rb - (x - xb) * (x - xb))) : 0);
          if (x > xa && x < xb) h = Math.max(h, w * (ra + (rb - ra) * (x - xa) / L));
          pts.push([x, h]);
        }
        out.push('<polygon points="' + pts.map(function (p) { return t.f2(p[0]) + "," + t.f2(CY - p[1]); }).concat(pts.slice().reverse().map(function (p) { return t.f2(p[0]) + "," + t.f2(CY + p[1]); })).join(" ") + '" fill="' + BLUE + '" fill-opacity="0.25" stroke-width="2" stroke-linejoin="round" ' + ink("stroke", BLUE) + "/>");
      } else {
        xa = 190; xb = 350; ball(xa, ra); ball(xb, rb); arrow(xa - ra - 8, xa - ra - 58); arrow(xb + rb + 8, xb + rb + 58);
        text(xa, CY + 7, NAMES[a - 30], true, 20); text(xb, CY + 7, NAMES[b - 30], true, 20);
      }
      if (v.stage < 3) { text(CX, 205, "92", true, 20); text(CX, 226, vi ? "điện tích của hạt nhân" : "charge of the nucleus"); }
      else { text(xa, 205, String(a), true, 20); text(CX, 205, "+", true, 20); text(xb, 205, String(b), true, 20); text(CX, 232, a + " + " + b + " = 92"); }
      return out.join("");
    }
  };
})());
