/* T2, chapter 4: the life of a cold drop in still air of 20 °C. The drop is as cold as the heat of the air and its own vapour make it. */
chbFigure("mfx-life-of-a-drop", (function () {
  var W = 440, H = 220, L = 62, R = 300, B = 178, T = 32, D = 2.4e-5;

  function full(t) {
    var k = t + 273.15, x = 1 - k / 647.096, a = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], p = [1, 1.5, 3, 3.5, 4, 7.5], s = 0, i;
    for (i = 0; i < 6; i++) { s += a[i] * Math.pow(x, p[i]); }
    return 22.064e6 * Math.exp(647.096 / k * s) / 8.314 / k;
  }
  function cold(moist) {
    var low = -40, high = 20, far = moist / 100 * full(20), mid, i;
    for (i = 0; i < 60; i++) {
      mid = (low + high) / 2;
      if (0.0257 * (20 - mid) > D * 44500 * (full(mid) - far)) { low = mid; } else { high = mid; }
    }
    return [mid, 8 * D * 0.018015 * (full(mid) - far) / 998];
  }
  function px(k) { return L + (R - L) * (k + 5) / 2.5; }
  function py(s) { return B - (B - T) * (Math.log(s) / Math.LN10 + 1.5) / 8; }
  function short(x, vi) { x = String(Number(x.toPrecision(2))); return vi ? x.replace(".", ",") : x; }
  function spoken(s, vi) {
    var units = [[1, "s", "s"], [60, "min", "min"], [3600, "h", "h"], [86400, "days", "ngày"]], i = 0;
    while (i < 3 && s >= (i === 2 ? 2 : 1) * units[i + 1][0]) { i++; }
    return short(s / units[i][0], vi) + " " + units[i][vi ? 2 : 1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = cold(v.moist), d = Math.pow(10, v.tens), s = d * d / c[1];
      return { width: 1000 * d, life: s, temp: c[0], say: s < 1 ? "blink" : s < 60 ? "fall" : s < 7200 ? "wait" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], b = cold(v.moist)[1], x = px(v.tens), y = py(m.life);
      [[-5, "10 µm"], [-4, vi ? "0,1 mm" : "0.1 mm"], [-3, "1 mm"]].forEach(function (p) {
        out.push('<line class="grid" x1="' + px(p[0]) + '" y1="' + T + '" x2="' + px(p[0]) + '" y2="' + B + '"/>');
        out.push('<text class="num" x="' + px(p[0]) + '" y="194" text-anchor="middle">' + p[1] + "</text>");
      });
      [[0.1, vi ? "0,1 s" : "0.1 s"], [1, "1 s"], [60, "1 min"], [3600, "1 h"], [86400, vi ? "1 ngày" : "1 day"]].forEach(function (p) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(p[0])) + '" x2="' + R + '" y2="' + t.f2(py(p[0])) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(p[0]) + 4) + '" text-anchor="end">' + p[1] + "</text>");
      });
      out.push('<path class="axis" d="M' + L + " " + T + "V" + B + "H" + R + '"/>');
      out.push('<text class="lab" x="12" y="20" text-anchor="start">' + (vi ? "đời sống của giọt" : "life of the drop") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="212" text-anchor="end">' + (vi ? "bề rộng lúc đầu" : "first width") + "</text>");
      out.push('<line class="path" x1="' + px(-5) + '" y1="' + t.f2(py(1e-10 / b)) + '" x2="' + px(-2.5) + '" y2="' + t.f2(py(1e-5 / b)) + '"/>');
      out.push('<path class="axis" stroke-dasharray="4 3" d="M' + t.f2(x) + " " + B + "V" + t.f2(y) + "H" + L + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>');
      out.push('<text class="lab" x="322" y="60" text-anchor="start">' + (vi ? "bề rộng" : "width") + "</text>");
      out.push('<text class="lab" x="322" y="78" text-anchor="start">' + (m.width < 0.0995 ? short(1000 * m.width, vi) + " µm" : short(m.width, vi) + " mm") + "</text>");
      out.push('<text class="lab" x="322" y="106" text-anchor="start">' + (vi ? "sống được" : "it lives") + "</text>");
      out.push('<text class="lab" x="322" y="124" text-anchor="start">' + spoken(m.life, vi) + "</text>");
      out.push('<text class="lab" x="322" y="152" text-anchor="start">' + (vi ? "giọt lạnh tới" : "it cools to") + "</text>");
      out.push('<text class="lab" x="322" y="170" text-anchor="start">' + t.num(m.temp, 1) + " °C</text>");
      return out.join("");
    },
  };
})());
