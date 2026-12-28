/* T6, chapter 9: the level of A in half a slab for a modulus on a slider, and the area under it, which is the share that works. See figure.yaml. */
chbFigure("pel-profile-slide", (function () {
  var W = 440, H = 290, L = 52, R = 300, TOP = 36, FOOT = 196, VIOLET = "#6D28D9";
  function px(s) { return L + (R - L) * s; }
  function py(c) { return FOOT - (FOOT - TOP) * c; }
  function level(p, s) { return Math.cosh(p * s) / Math.cosh(p); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.modulus, share = Math.tanh(p) / p;
      return { middle: 100 / Math.cosh(p), share: 100 * share, say: share >= 0.95 ? "awake" : share > 1 / 3 ? "between" : "skin" };
    },
    draw: function (v, m, t) {
      var p = v.modulus, vi = t.lang === "vi", out = [], d = "", i, s, c;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 80; i++) { s = i / 80; d += (i ? "L" : "M") + t.f2(px(s)) + " " + t.f2(py(level(p, s))); }
      out.push('<path fill="' + VIOLET + '" fill-opacity="0.25" d="' + d + "L" + R + " " + FOOT + "L" + L + " " + FOOT + 'Z"/>');
      [0, 0.5, 1].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + "</text>");
      });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 10) + '"/>');
      out.push('<path fill="none" stroke="' + VIOLET + '" stroke-width="2.6" d="' + d + '"/>');
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "A, so với bên ngoài" : "A, as a share of outside") + "</text>");
      out.push('<text class="lab" x="' + L + '" y="' + (FOOT + 17) + '" text-anchor="start">' + (vi ? "giữa tấm" : "middle") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="' + (FOOT + 17) + '" text-anchor="end">' + (vi ? "mặt hở" : "open side") + "</text>");
      for (i = 0; i < 62; i++) {                                              /* the same half of the slab from the side */
        c = level(p, (i + 0.5) / 62);
        out.push('<rect x="' + t.f2(L + 4 * i) + '" y="228" width="4.3" height="38" fill="' + VIOLET + '" fill-opacity="' + t.f2(0.04 + 0.7 * c) + '"/>');
      }
      out.push('<rect x="' + L + '" y="228" width="' + (R - L) + '" height="38" fill="none" stroke="#A8876A" stroke-width="1.6"/>');
      out.push('<rect x="350" y="' + TOP + '" width="34" height="' + (FOOT - TOP) + '" fill="none" stroke="#A8876A" stroke-width="1.6"/>');
      out.push('<rect x="350" y="' + t.f2(FOOT - (FOOT - TOP) * m.share / 100) + '" width="34" height="' + t.f2((FOOT - TOP) * m.share / 100) + '" fill="' + VIOLET + '" fill-opacity="0.45"/>');
      out.push('<text class="lab" x="367" y="' + (FOOT + 17) + '" text-anchor="middle">' + (vi ? "phần làm việc" : "share that works") + "</text>");
      return out.join("");
    },
  };
})());
