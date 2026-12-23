/* A2, chapter 9: the line shape of two places with equal shares under exchange; see figure.yaml. */
chbFigure("exh-rate-slider", (function () {
  var W = 460, H = 250, BLUE = "#1D4ED8", GREY = "#6B7280", X0 = 20, X1 = 440, Y0 = 206, UP = 176, SPAN = 200;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function x(hz) { return X0 + (SPAN - hz) / (2 * SPAN) * (X1 - X0); }
  function height(nu, d, k) {
    // the real part of (A + B) / (A B - k k) with A, B = R + k + 2 pi i (nu -+ d/2) and the shares one half
    var r = Math.PI + k, p = 2 * Math.PI * (nu - d / 2), q = 2 * Math.PI * (nu + d / 2);
    var re = r * r - p * q - k * k, im = r * (p + q), a = r + k, b = (p + q) / 2;
    return (a * re + b * im) / (re * re + im * im);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.pow(10, v.tempo), s = k / v.distance, m = Math.PI / Math.SQRT2, more = Math.PI * v.distance * v.distance / (2 * k);
      return { jumps: k, stay: 1000 / k, ratio: s, say: k / Math.PI < 2 ? "sharp" : s < 0.96 * m ? "lean" : s < 1.04 * m ? "melt" : more > 2 ? "broad" : "one" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], at = [], i, u, top = 0, path = "", d = v.distance;
      for (i = 0; i <= 300; i++) at.push(-SPAN + i * 2 * SPAN / 300);
      for (i = -60; i <= 60; i++) { u = 12 * Math.sinh(i / 15) / Math.sinh(4); at.push(u, u - d / 2, u + d / 2); }
      at = at.filter(function (a) { return a >= -SPAN && a <= SPAN; }).sort(function (a, b) { return b - a; });
      at = at.map(function (a) { u = height(a, d, m.jumps); top = Math.max(top, u); return [a, u]; });
      at.forEach(function (p, j) { path += (j ? "L" : "M") + t.f2(x(p[0])) + " " + t.f2(Y0 - UP * p[1] / top); });
      [d / 2, -d / 2].forEach(function (h) {
        out.push('<line x1="' + t.f2(x(h)) + '" y1="18" x2="' + t.f2(x(h)) + '" y2="' + Y0 + '" stroke-width="1.2" stroke-dasharray="5 4" ' + ink("stroke", GREY) + "/>");
      });
      out.push('<line class="ax" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      [150, 100, 50, 0, -50, -100, -150].forEach(function (h) {
        out.push('<line class="ax" x1="' + t.f2(x(h)) + '" y1="' + Y0 + '" x2="' + t.f2(x(h)) + '" y2="' + (Y0 + 5) + '"/>');
        out.push('<text class="num" x="' + t.f2(x(h)) + '" y="' + (Y0 + 19) + '" text-anchor="middle">' + String(h).replace("-", "\u2212") + "</text>");
      });
      out.push('<text class="lab" x="' + W / 2 + '" y="' + (H - 6) + '" text-anchor="middle">' +
        (t.lang === "vi" ? "khoảng cách tới điểm giữa, tính bằng hertz" : "distance from the middle in hertz") + "</text>");
      out.push('<path d="' + path + '" fill="none" stroke-width="2.2" stroke-linejoin="round" ' + ink("stroke", BLUE) + "/>");
      return out.join("");
    },
  };
})());
