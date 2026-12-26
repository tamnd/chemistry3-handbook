/* B3, chapter 5: how many times slower C becomes U than at 37 degrees, by the equation of Eyring. The scale on the left is a scale of tens. The still twin
   is figs/B3/b3-05-slide-the-temperature.py. */
chbFigure("cold-slows-water", (function () {
  var W = 440, H = 290, X0 = 62, X1 = 424, Y0 = 244, Y1 = 26, LOW = -1.4, HIGH = 4, DH = 23.4 * 4184, R = 8.314462618, INK = "#1D4ED8";
  function px(t) { return X0 + (X1 - X0) * (t + 20) / 80; }
  function py(l) { return Y0 - (Y0 - Y1) * (l - LOW) / (HIGH - LOW); }
  function slower(t) { var a = 310.15, b = t + 273.15; return a / b * Math.exp(DH / R * (1 / b - 1 / a)); }
  function way(a, b, f2) {
    var d = [];
    for (var t = a; t <= b; t += 2) d.push(f2(px(t)) + " " + f2(py(Math.log10(slower(t)))));
    return "M" + d.join("L");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = slower(v.t);
      return { slower: s, day: s, say: v.t === 37 ? "body" : v.t > 37 ? "warm" : v.t < 0 ? "ice" : "cool" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", y = py(Math.log10(m.slower)), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      out.push('<rect x="' + X0 + '" y="' + Y1 + '" width="' + f2(px(0) - X0) + '" height="' + (Y0 - Y1) + '" fill="#0EA5E9" fill-opacity="0.12"/>');
      for (k = -1; k <= 4; k++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + f2(py(k)) + '" x2="' + X1 + '" y2="' + f2(py(k)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + f2(py(k) + 3.5) + '">' + (k < 0 ? "1/10" : t.num(Math.pow(10, k), 0)) + "</text>");
      }
      for (k = -20; k <= 60; k += 10) out.push('<text class="num" text-anchor="middle" x="' + f2(px(k)) + '" y="' + (Y0 + 15) + '">' + t.num(k, 0) + "</text>");
      out.push('<path class="axis" d="M' + X0 + "," + Y1 + "V" + Y0 + "H" + X1 + '"/>');
      out.push('<path fill="none" stroke="' + INK + '" stroke-width="2.2" stroke-dasharray="6 4" d="' + way(-20, 0, f2) + '"/>');
      out.push('<path fill="none" stroke="' + INK + '" stroke-width="2.4" d="' + way(0, 60, f2) + '"/>');
      out.push('<path class="ref" d="M' + X0 + "," + f2(y) + "H" + f2(px(v.t)) + "V" + Y0 + '"/>');
      out.push('<circle cx="' + f2(px(v.t)) + '" cy="' + f2(y) + '" r="6" fill="' + INK + '" stroke="#FFFFFF" stroke-width="1.5"/>');
      out.push('<text class="lab" x="8" y="15">' + (vi ? "chậm hơn ở 37 °C bao nhiêu lần" : "times slower than at 37 °C") + "</text>");
      out.push('<text class="lab" text-anchor="middle" x="' + f2(px(-6)) + '" y="' + (Y1 + 15) + '">' + (vi ? "băng" : "ice") + "</text>");
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="' + (Y0 + 34) + '">' + (vi ? "nhiệt độ, °C" : "temperature, °C") + "</text>");
      return out.join("");
    },
  };
})());
