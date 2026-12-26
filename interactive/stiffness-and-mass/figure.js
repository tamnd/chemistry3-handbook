/* P5, chapter 4: the reader moves the stiffness of a bond and chooses the pair of atoms. The still picture is figs/P5/p5-04-stiffness-and-mass.py. */
chbFigure("stiffness-and-mass", (function () {
  var W = 420, H = 300, S = 130.2791, X0 = 60, X1 = 392, Y0 = 40, Y1 = 240, KM = 2400, NM = 6600;
  var MASS = [0.97959, 6.85621, 63.4522], REAL = [2885.98, 2143.27, 213.3], NAME = ["HCl", "CO", "I₂"], INK = ["#0F766E", "#C2410C", "#7C3AED"], DASH = ["", "7 4", "2 4"];
  function place(k, m) { return S * Math.sqrt(k / m); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { mass: MASS[v.pair - 1], place: place(v.stiff, MASS[v.pair - 1]), say: ["light", "middle", "heavy"][v.pair - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, i, d, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function X(s) { return t.f2(X0 + (X1 - X0) * s / KM); }
      function Y(n) { return t.f2(Y1 - (Y1 - Y0) * n / NM); }
      out.push('<text class="lab" x="14" y="20">' + (vi ? "vị trí của vạch, cm⁻¹" : "place of the line, cm⁻¹") + "</text>");
      for (k = 0; k <= 6000; k += 2000) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k) + '" y2="' + Y(k) + '"/><text class="num" x="' + (X0 - 8) + '" y="' + t.f2(+Y(k) + 4) + '" text-anchor="end">' + t.num(k, 0) + "</text>");
      for (k = 0; k <= 2000; k += 500) out.push('<line class="axis" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y1 + '" y2="' + (Y1 + 5) + '"/><text class="num" x="' + X(k) + '" y="' + (Y1 + 19) + '" text-anchor="middle">' + t.num(k, 0) + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y1 + '" y2="' + Y1 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y1 + 40) + '" text-anchor="end">' + (vi ? "độ cứng của liên kết, N/m" : "stiffness of the bond, N/m") + "</text>");
      for (i = 0; i < 3; i++) {
        d = "";
        for (k = 0; k <= 60; k++) d += (k ? "L" : "M") + X(KM * k * k / 3600) + " " + Y(place(KM * k * k / 3600, MASS[i]));
        out.push('<path d="' + d + '" fill="none" stroke="' + INK[i] + '" stroke-width="' + (i === v.pair - 1 ? 3 : 1.4) + '"' + (DASH[i] ? ' stroke-dasharray="' + DASH[i] + '"' : "") + "/>");
        k = MASS[i] * REAL[i] * REAL[i] / S / S;
        out.push('<circle cx="' + X(k) + '" cy="' + Y(REAL[i]) + '" r="4.5" fill="' + INK[i] + '"/><text class="lab" x="' + t.f2(+X(k) + (i === 2 ? 30 : 8)) + '" y="' + t.f2(+Y(REAL[i]) + (i === 2 ? -11 : 17)) + '" style="fill:' + INK[i] + '">' + NAME[i] + "</text>");
      }
      out.push('<line x1="' + X(v.stiff) + '" x2="' + X(v.stiff) + '" y1="' + Y1 + '" y2="' + Y(m.place) + '" stroke="#6B7280" stroke-dasharray="4 4"/><line x1="' + X0 + '" x2="' + X(v.stiff) + '" y1="' + Y(m.place) + '" y2="' + Y(m.place) + '" stroke="#6B7280" stroke-dasharray="4 4"/>');
      out.push('<circle cx="' + X(v.stiff) + '" cy="' + Y(m.place) + '" r="7" fill="#FFFFFF" stroke="' + INK[v.pair - 1] + '" stroke-width="3"/>');
      return out.join("");
    },
  };
})());
