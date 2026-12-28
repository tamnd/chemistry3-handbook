/* T6, chapter 12: the surface and the number of bubbles for one tenth of gas, against their size, with a small piece of the mixture. See figure.yaml. */
chbFigure("bub-bubble-size", (function () {
  var W = 440, H = 290, L = 46, R = 236, TOP = 40, FOOT = 228, TANK = "#1864AB", SKIN = "#1E5A96", X0 = 266, Y0 = 48, EDGE = 156, MM = EDGE / 15;
  function area(d) { return 600 / d; }
  function count(d, volume) { return 0.6 * volume / (Math.PI * d * d * d); }
  function px(d) { return L + (R - L) * d / 8; }
  function py(a) { return FOOT - (FOOT - TOP) * a / 600; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { surface: area(v.size), number: count(v.size, 1e9) / 1e6, piece: count(v.size, 3375), say: v.size < 1.75 ? "small" : v.size < 4.25 ? "middle" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", i, n = Math.round(m.piece), r = v.size * MM / 2, room = EDGE - 2 * r, x, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 200, 400, 600].forEach(function (a) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(a)) + '" x2="' + R + '" y2="' + t.f2(py(a)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(a) + 4) + '" text-anchor="end">' + a + "</text>");
      });
      [0, 2, 4, 6, 8].forEach(function (s) { out.push('<text class="num" x="' + t.f2(px(s)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + s + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      for (i = 0; i <= 140; i++) d += (d ? "L" : "M") + t.f2(px(1 + i / 20)) + " " + t.f2(py(area(1 + i / 20)));
      out.push('<path fill="none" stroke="' + TANK + '" stroke-width="2.6" d="' + d + '"/>');
      out.push('<circle class="dot" cx="' + t.f2(px(v.size)) + '" cy="' + t.f2(py(m.surface)) + '" r="5"/>');
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "bề mặt trong 1 m³, m²" : "surface in 1 m³, m²") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "đường kính bọt khí, mm" : "diameter of the bubbles, mm") + "</text>");
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + EDGE + '" height="' + EDGE + '" fill="' + TANK + '" fill-opacity="0.12"/>');
      for (i = 0; i < n; i++) {
        x = X0 + r + room * ((0.12 + 0.7548776662466927 * (i + 1)) % 1);
        y = Y0 + r + room * ((0.21 + 0.5698402909980532 * (i + 1)) % 1);
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="' + t.f2(r) + '" fill="#ffffff" fill-opacity="0.8" stroke="' + SKIN + '" stroke-width="' + (r < 8 ? 0.8 : 1.6) + '"/>');
      }
      out.push('<text class="lab" x="' + (X0 + EDGE / 2) + '" y="' + (Y0 - 8) + '" text-anchor="middle">' + (vi ? "một mẩu nhỏ, nhìn xuyên qua" : "a small piece, seen through") + "</text>");
      out.push('<text class="num" x="' + (X0 + EDGE / 2) + '" y="' + (Y0 + EDGE + 18) + '" text-anchor="middle">15 mm × 15 mm × 15 mm</text>');
      out.push('<text class="lab" x="' + (X0 + EDGE / 2) + '" y="' + (Y0 + EDGE + 38) + '" text-anchor="middle">' + (vi ? "khoảng " + n + " bọt khí" : "about " + n + (n === 1 ? " bubble" : " bubbles")) + "</text>");
      return out.join("");
    },
  };
})());
