/* T6, chapter 4: the slope of the adiabatic line and the steam that comes along. See figure.yaml. */
chbFigure("wrm-inert-gas-tilts", (function () {
  var W = 440, H = 290, L = 48, R = 400, FOOT = 236, TOP = 48, T0 = 250, T1 = 500;

  function px(t) { return L + (R - L) * (t - T0) / (T1 - T0); }
  function py(x) { return FOOT - (FOOT - TOP) * x; }
  function rise(s) { return 1200 / (7 + s); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = rise(v.s);
      return { rise: r, half: v.u + r / 2, say: v.s <= 3 ? "few" : v.s >= 9 ? "many" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + t.num(y, 1) + "</text>");
      });
      [250, 300, 350, 400, 450, 500].forEach(function (y) { out.push('<text class="num" x="' + t.f2(px(y)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + y + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 10) + "V" + FOOT + "H" + (R + 10) + '"/>');
      out.push('<path class="ref" d="M' + t.f2(px(v.u)) + " " + FOOT + "L" + t.f2(px(v.u + 120)) + " " + TOP + '"/>');
      out.push('<path class="path" d="M' + t.f2(px(v.u)) + " " + FOOT + "L" + t.f2(px(v.u + m.rise)) + " " + TOP + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(m.half)) + '" cy="' + t.f2(py(0.5)) + '"/>');
      out.push('<text class="lab" x="6" y="20" text-anchor="start">' + (vi ? "độ chuyển hóa" : "conversion") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      return out.join("");
    },
  };
})());
