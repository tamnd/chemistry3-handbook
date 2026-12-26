/* O3, chapter 11: 100 bonds that open, their ways, and the two rates that follow. The still picture is figs/O3/o3-11-road-with-three-stops.py. */
chbFigure("return-builder", (function () {
  var W = 420, H = 316, X0 = 48, X1 = 396, Y0 = 266, Y1 = 118, HOURS = 20, INK = ["#0F6868", "#B7791F", "#86198F"];
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = v.home / 100, q = v.lost / 100, p = 5 * (1 - f), h = 5 * (1 - f + f * q);
      return { kp: p, kh: h, ratio: h / p, say: v.home === 0 ? "none" : v.lost === 0 ? "hidden" : h / p > 2 ? "most" : "some" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, vi = t.lang === "vi", lost = v.home * v.lost / 100, at = X0, w = X1 - X0;
      var parts = [[100 - v.home, INK[0], vi ? "sản phẩm" : "product"], [v.home - lost, INK[1], vi ? "về, còn nguyên" : "home, hand kept"], [lost, INK[2], vi ? "về, đã mất" : "home, hand lost"]];
      out.push('<text class="lab" x="' + X0 + '" y="17">' + (vi ? "100 liên kết mở ra:" : "100 bonds open:") + "</text>");
      parts.forEach(function (a, i) {
        if (a[0] > 0) out.push('<rect x="' + t.f2(at) + '" y="26" width="' + t.f2(w * a[0] / 100) + '" height="20" fill="' + a[1] + '" stroke="#FFFFFF" stroke-width="1"/>');
        at += w * a[0] / 100;
        k = X0 + [0, 104, 232][i];
        out.push('<rect x="' + k + '" y="56" width="10" height="10" fill="' + a[1] + '"/><text class="num" x="' + (k + 14) + '" y="65">' + a[2] + '</text><text class="num" x="' + (k + 14) + '" y="80">' + t.num(a[0], a[0] % 1 ? 1 : 0) + "</text>");
      });
      function X(h) { return t.f2(X0 + w * h / HOURS); }
      function Y(p) { return t.f2(Y0 - (Y0 - Y1) * p); }
      for (k = 0; k <= 20; k += 5) out.push('<line class="grid" x1="' + X(k) + '" x2="' + X(k) + '" y1="' + Y0 + '" y2="' + Y1 + '"/><text class="num" x="' + X(k) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>");
      for (k = 0; k <= 4; k++) out.push('<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y(k / 4) + '" y2="' + Y(k / 4) + '"/><text class="num" x="' + (X0 - 7) + '" y="' + t.f2(+Y(k / 4) + 4) + '" text-anchor="end">' + 25 * k + "</text>");
      out.push('<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + Y0 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + Y0 + '" y2="' + Y1 + '"/>');
      function curve(rate, ink, wide, dash) {
        for (var j = 0, s = ""; j <= 80; j++) s += (j ? "L" : "M") + X(j / 4) + " " + Y(Math.exp(-rate * 1e-5 * 3600 * j / 4));
        out.push('<path d="' + s + '" fill="none" stroke="' + ink + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="7 4"' : "") + "/>");
      }
      curve(m.kp, INK[0], 3, false);
      curve(m.kh, INK[2], 2.2, true);
      out.push('<text class="num" x="' + X0 + '" y="106">' + (vi ? "% của lúc đầu: " : "% of the start: ") + '<tspan fill="' + INK[0] + '">' + (vi ? "RX còn lại (nét liền)" : "RX that is left (solid)") + '</tspan>, <tspan fill="' + INK[2] + '">' + (vi ? "độ quay cực (nét đứt)" : "turning of light (dashed)") + "</tspan></text>");
      out.push('<text class="lab" x="' + X1 + '" y="' + (Y0 + 38) + '" text-anchor="end">' + (vi ? "thời gian, giờ" : "time, hours") + "</text>");
      return out.join("");
    },
  };
})());
