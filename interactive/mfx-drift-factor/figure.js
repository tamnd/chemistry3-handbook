/* T2, chapter 4: the share of the vapour across the film when the air stands still, and the drift factor. The vapour pressure is that of Wagner and Pruss. */
chbFigure("mfx-drift-factor", (function () {
  var W = 440, H = 220, L = 44, R = 264, B = 182, T = 34;

  function share(t) {
    var k = t + 273.15, x = 1 - k / 647.096, a = [-7.85951783, 1.84408259, -11.7866497, 22.6807411, -15.9618719, 1.80122502], p = [1, 1.5, 3, 3.5, 4, 7.5], s = 0, i;
    for (i = 0; i < 6; i++) { s += a[i] * Math.pow(x, p[i]); }
    return 22.064e6 * Math.exp(647.096 / k * s) / 101325;
  }
  function px(z) { return L + (R - L) * z; }
  function py(y) { return B - (B - T) * y; }
  function rest(v) { return v.moist / 100 * share(20); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var y1 = share(v.temp), y2 = rest(v), f = Math.log((1 - y2) / (1 - y1)) / (y1 - y2);
      return { share: y1, factor: f, say: f < 1.05 ? "simple" : f < 1.5 ? "some" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y1 = m.share, y2 = rest(v), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, d = "";
      for (k = 0; k <= 4; k++) {
        out.push('<line class="grid" x1="' + L + '" y1="' + py(k / 4) + '" x2="' + R + '" y2="' + py(k / 4) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + (py(k / 4) + 4) + '" text-anchor="end">' + String(k / 4).replace(".", vi ? "," : ".") + "</text>");
      }
      out.push('<path class="axis" d="M' + L + " " + T + "V" + B + "H" + R + '"/>');
      out.push('<text class="lab" x="12" y="20" text-anchor="start">' + (vi ? "tỉ phần hơi trong khí" : "share of the vapour in the gas") + "</text>");
      out.push('<text class="lab" x="' + L + '" y="204" text-anchor="middle">' + (vi ? "nước" : "water") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="204" text-anchor="middle">' + (vi ? "miệng cốc" : "rim") + "</text>");
      out.push('<line class="axis" stroke-dasharray="4 3" x1="' + px(0) + '" y1="' + t.f2(py(y1)) + '" x2="' + px(1) + '" y2="' + t.f2(py(y2)) + '"/>');
      for (k = 0; k <= 50; k++) { d += (k ? "L" : "M") + t.f2(px(k / 50)) + " " + t.f2(py(1 - (1 - y1) * Math.pow((1 - y2) / (1 - y1), k / 50))); }
      out.push('<path class="path" fill="none" d="' + d + '"/>');
      out.push('<circle class="dot" r="5" cx="' + px(0) + '" cy="' + t.f2(py(y1)) + '"/><circle class="dot" r="5" cx="' + px(1) + '" cy="' + t.f2(py(y2)) + '"/>');
      out.push('<text class="lab" x="292" y="62" text-anchor="start">' + (vi ? "hệ số trôi" : "drift factor") + "</text>");
      out.push('<text class="lab" x="292" y="82" text-anchor="start">' + t.num(m.factor, 2) + "</text>");
      out.push('<text class="lab" x="292" y="126" text-anchor="start">' + (vi ? "nét đứt:" : "dashed:") + "</text>");
      out.push('<text class="lab" x="292" y="144" text-anchor="start">' + (vi ? "không có dòng trôi" : "without the drift") + "</text>");
      return out.join("");
    },
  };
})());
