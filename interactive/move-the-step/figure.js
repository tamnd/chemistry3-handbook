/* P6, chapter 8: the twelve points of diamond of the paper of 1907, and the curve of one step that the reader moves; see figure.yaml. */
chbFigure("move-the-step", (function () {
  var W = 440, H = 270, R3 = 3 * 8.31446261815324, CAL = 4.184, X0 = 46, X1 = 424, Y0 = 226, Y1 = 32;
  var CURVE = "#0F6868", DOT = "#111827", GREY = "#6B7280";
  var POINTS = [[222.4, 0.762], [262.4, 1.146], [283.7, 1.354], [306.4, 1.582], [331.3, 1.838], [358.5, 2.118], [413.0, 2.661], [479.2, 3.280], [520.0, 3.631],
    [879.7, 5.290], [1079.7, 5.387], [1258.0, 5.507]];
  function heat(s, T) {
    var x = s / T, e = Math.exp(-x);
    return R3 * x * x * e / ((1 - e) * (1 - e));
  }
  function px(T) { return X0 + (X1 - X0) * T / 1400; }
  function py(q) { return Y0 - (Y0 - Y1) * q / 27; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = 0, low = 0;
      POINTS.forEach(function (p) {
        var d = heat(v.step, p[0]) - CAL * p[1];
        sum += d * d;
        if (d < 0) low += 1;
      });
      var miss = Math.sqrt(sum / POINTS.length);
      return { miss: miss, low: low, room: heat(v.step, 298.15), say: miss < 0.6 ? "good" : v.step < 1296 ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, T, d = "", q;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (i = 0; i <= 25; i += 5) {
        out.push('<line x1="' + X0 + '" y1="' + t.f2(py(i)) + '" x2="' + X1 + '" y2="' + t.f2(py(i)) + '" stroke="' + GREY + '" stroke-width="' + (i ? 0.3 : 1.2) + '"/>');
        out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 1400; i += 200) out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + i + "</text>");
      out.push('<line x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '" stroke="' + GREY + '" stroke-width="1.2"/>');
      out.push('<line x1="' + X0 + '" y1="' + t.f2(py(R3)) + '" x2="' + X1 + '" y2="' + t.f2(py(R3)) + '" stroke="' + GREY + '" stroke-width="1" stroke-dasharray="5 4"/>');
      for (T = 20; T <= 1400; T += 10) d += (d ? "L" : "M") + t.f2(px(T)) + " " + t.f2(py(heat(v.step, T)));
      POINTS.forEach(function (p) {
        q = heat(v.step, p[0]);
        out.push('<line x1="' + t.f2(px(p[0])) + '" y1="' + t.f2(py(q)) + '" x2="' + t.f2(px(p[0])) + '" y2="' + t.f2(py(CAL * p[1])) + '" stroke="#B45309" stroke-width="2"/>');
      });
      out.push('<path d="' + d + '" fill="none" stroke="' + CURVE + '" stroke-width="2.4"/>');
      POINTS.forEach(function (p) { out.push('<circle cx="' + t.f2(px(p[0])) + '" cy="' + t.f2(py(CAL * p[1])) + '" r="4" fill="' + DOT + '" stroke="#ffffff" stroke-width="0.6"/>'); });
      out.push('<text class="lab" x="8" y="18">' + (vi ? "nhiệt, J/(K mol)" : "heat, J/(K mol)") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="262" text-anchor="end">T / K</text>');
      out.push('<text class="lab" x="' + X1 + '" y="186" text-anchor="end" style="fill:' + CURVE + '">' + (vi ? "bậc: " : "step: ") + v.step + " K</text>");
      out.push('<text class="lab" x="' + X1 + '" y="206" text-anchor="end">' + (vi ? "chấm: in năm 1907" : "dots: printed in 1907") + "</text>");
      return out.join("");
    }
  };
})());
