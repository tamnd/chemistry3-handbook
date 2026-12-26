/* T1, chapter 8: the zero of the enthalpy slides up and down, and the step from 40 to 60 degrees stays; see figure.yaml. */
chbFigure("enf-the-zero-does-not-matter", (function () {
  var W = 460, H = 280, CP = 4.18, RED = "#B91C1C", GREY = "#465B73", X0 = 56, X1 = 392, Y0 = 236, Y1 = 34, LOW = -420, HIGH = 420;
  function px(t) { return X0 + (X1 - X0) * t / 100; }
  function py(h) { return Y0 - (Y0 - Y1) * (h - LOW) / (HIGH - LOW); }
  function text(x, y, s, side, colour) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (colour ? ";fill:" + colour : "") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = CP * (40 - v.zero), b = CP * (60 - v.zero);
      return { low: a, high: b, step: b - a, say: v.zero === 0 ? "book" : v.zero <= 40 ? "small" : "below" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function num(x) { var s = x.toFixed(1); if (s === "-0.0") s = "0.0"; s = s.replace("-", "\u2212"); return vi ? s.replace(".", ",") : s; }
      [-400, -200, 0, 200, 400].forEach(function (h) { out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(h).toFixed(1) + '" y2="' + py(h).toFixed(1) + '" style="stroke-opacity:' + (h ? 0.2 : 0.9) + '"/>' + text(X0 - 6, py(h) + 4, String(h).replace("-", "\u2212"), "end"); });
      out += '<line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>';
      [0, 20, 40, 60, 80, 100].forEach(function (a) { out += '<line class="axis" x1="' + px(a) + '" x2="' + px(a) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>' + text(px(a), Y0 + 17, String(a)); });
      out += text(X0 - 40, 18, vi ? "enthalpy, kJ/kg" : "enthalpy, kJ/kg", "start") + text((X0 + X1) / 2, Y0 + 34, vi ? "nhiệt độ, °C" : "temperature, °C");
      out += '<line x1="' + px(0) + '" y1="' + py(0) + '" x2="' + px(100) + '" y2="' + py(100 * CP) + '" stroke="' + GREY + '" stroke-width="1.4" stroke-dasharray="5 4"/>';
      out += '<line x1="' + px(0) + '" y1="' + py(-CP * v.zero).toFixed(1) + '" x2="' + px(100) + '" y2="' + py(CP * (100 - v.zero)).toFixed(1) + '" stroke="' + RED + '" stroke-width="2.4"/>';
      out += '<circle cx="' + px(v.zero).toFixed(1) + '" cy="' + py(0).toFixed(1) + '" r="5" fill="none" stroke="' + RED + '" stroke-width="2"/>';
      var a = [px(40), py(m.low)], b = [px(60), py(m.high)];
      out += '<path d="M' + a[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + b[0].toFixed(1) + " " + a[1].toFixed(1) + "L" + b[0].toFixed(1) + " " + b[1].toFixed(1) + '" fill="none" stroke="' + RED + '" stroke-width="1.6"/>';
      out += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="4" fill="' + RED + '"/><circle cx="' + b[0].toFixed(1) + '" cy="' + b[1].toFixed(1) + '" r="4" fill="' + RED + '"/>';
      return out + text(b[0] + 6, (a[1] + b[1]) / 2 + 9, num(m.step), "start", RED);
    },
  };
})());
