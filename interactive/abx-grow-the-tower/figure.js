/* T2, chapter 10: the share in the gas and the share at rest with the water, along a tower that you make higher. */
chbFigure("abx-grow-the-tower", (function () {
  var W = 440, H = 220, L = 46, R = 306, B = 176, T = 34, K = 1.2, LEAST = 1.14, FEED = 2;

  function fall(phi, n) {
    return Math.abs(phi - 1) < 1e-9 ? 1 + n : (Math.exp((1 - 1 / phi) * n) - 1 / phi) / (1 - 1 / phi);
  }
  function px(z) { return L + (R - L) * z / 8; }
  function py(s) { return B - (B - T) * s / FEED; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var phi = v.water * LEAST / K, n = v.high / v.unit, top = FEED / fall(phi, n);
      return { top: top, rest: (FEED - top) / phi, chances: n, say: top < 0.105 ? "clean" : v.water < 1.001 ? "starved" : "short" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], phi = v.water * LEAST / K, a = [], b = [], i, z, s;
      for (i = 0; i <= 8; i += 2) {
        out.push('<line class="grid" x1="' + px(i) + '" y1="' + T + '" x2="' + px(i) + '" y2="' + B + '"/>');
        out.push('<text class="num" x="' + px(i) + '" y="192" text-anchor="middle">' + i + "</text>");
      }
      for (i = 0; i <= 2; i++) {
        out.push('<line class="grid" x1="' + L + '" y1="' + py(i) + '" x2="' + R + '" y2="' + py(i) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + (py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 60; i++) {
        z = v.high * i / 60;
        s = m.top * fall(phi, (v.high - z) / v.unit);
        a.push(t.f2(px(z)) + " " + t.f2(py(s)));
        b.push(t.f2(px(z)) + " " + t.f2(py((s - m.top) / phi)));
      }
      out.push('<path class="axis" d="M' + L + " " + T + "V" + B + "H" + R + '"/>');
      out.push('<text class="lab" x="12" y="20" text-anchor="start">' + (vi ? "phần của khí tan, %" : "share in percent") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="211" text-anchor="end">' + (vi ? "độ cao tính từ đáy, m" : "height over the bottom in m") + "</text>");
      out.push('<path class="axis" stroke-dasharray="4 3" d="M' + t.f2(px(v.high)) + " " + B + "V" + T + '"/>');
      out.push('<path class="path" d="M' + a.join("L") + '"/>');
      out.push('<path class="path" stroke-dasharray="6 4" d="M' + b.join("L") + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(v.high)) + '" cy="' + t.f2(py(m.top)) + '"/>');
      [[52, vi ? "ra ở đỉnh" : "leaves the top"], [70, t.num(m.top, 2) + " %"], [98, vi ? "nét đứt: cân bằng" : "dashed: at rest"], [114, vi ? "với nước" : "with the water"], [142, vi ? "đơn vị chuyển" : "transfer units"], [160, t.num(m.chances, 1)]].forEach(function (p) {
        out.push('<text class="lab" x="322" y="' + p[0] + '" text-anchor="start">' + p[1] + "</text>");
      });
      return out.join("");
    },
  };
})());
