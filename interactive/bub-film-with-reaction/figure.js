/* T6, chapter 12: the concentration of a gas in a film with a first-order reaction, for one Hatta number, with an empty bulk. See figure.yaml. */
chbFigure("bub-film-with-reaction", (function () {
  var W = 440, H = 290, L = 50, R = 330, TOP = 44, FOOT = 228, GAS = "#6D28D9", TANK = "#1864AB", SKIN = "#1E5A96";
  function share(u, h) { return Math.sinh(h * (1 - u)) / Math.sinh(h); }
  function px(u) { return L + (R - L) * u; }
  function py(c) { return FOOT - (FOOT - TOP) * c; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.hatta;
      return { factor: h / Math.tanh(h), middle: 100 * share(0.5, h), say: h < 0.35 ? "straight" : h < 2.95 ? "both" : "film" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", i, h = v.hatta, reach = 1 / m.factor;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + L + '" y="' + TOP + '" width="' + (R - L) + '" height="' + (FOOT - TOP) + '" fill="' + GAS + '" fill-opacity="0.08"/>');
      out.push('<rect x="' + R + '" y="' + TOP + '" width="' + (W - R - 8) + '" height="' + (FOOT - TOP) + '" fill="' + TANK + '" fill-opacity="0.12"/>');
      [0, 0.25, 0.5, 0.75, 1].forEach(function (c) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(c)) + '" x2="' + R + '" y2="' + t.f2(py(c)) + '"/>');
        if (c * 2 === Math.round(c * 2)) out.push('<text class="num" x="' + (L - 8) + '" y="' + t.f2(py(c) + 4) + '" text-anchor="end">' + t.num(c, c === 0.5 ? 1 : 0) + "</text>");
        if (c * 2 === Math.round(c * 2)) out.push('<text class="num" x="' + t.f2(px(c)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + t.num(c, c === 0.5 ? 1 : 0) + "</text>");
      });
      out.push('<path class="axis" d="M' + L + " " + FOOT + "H" + R + '"/>');
      out.push('<path fill="none" stroke="#5F6B7A" stroke-width="1.4" stroke-dasharray="5 4" d="M' + L + " " + TOP + "L" + t.f2(px(reach)) + " " + FOOT + '"/>');
      for (i = 0; i <= 120; i++) d += (d ? "L" : "M") + t.f2(px(i / 120)) + " " + t.f2(py(share(i / 120, h)));
      out.push('<path fill="none" stroke="' + GAS + '" stroke-width="3" d="' + d + "H" + (W - 8) + '"/>');
      out.push('<path fill="none" stroke="' + SKIN + '" stroke-width="4" d="M' + L + " " + TOP + "V" + FOOT + '"/>');
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "khí, so với giá trị ở bề mặt" : "gas, as a share of the value at the skin") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (TOP - 7) + '" text-anchor="middle">' + (vi ? "màng" : "film") + "</text>");
      out.push('<text class="lab" x="' + (R + W - 8) / 2 + '" y="' + (TOP - 7) + '" text-anchor="middle">' + (vi ? "khối chất lỏng" : "bulk") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "đường đi qua màng, so với bề dày của nó" : "way through the film, as a share of its thickness") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 54) + '" text-anchor="middle">' + (vi ? "đường đứt nét: độ dốc ngay tại bề mặt" : "dashed line: the slope at the skin") + "</text>");
      return out.join("");
    },
  };
})());
