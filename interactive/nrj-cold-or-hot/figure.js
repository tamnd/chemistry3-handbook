/* T3, chapter 6: the energy for one kilogram of dry product, made in water.
   warm = 0.00418 (T - 20) / w (1 - b), stir = 0.0036 t / w, dry = 2.59 (1 - w) / w (1 - b), all in MJ. */
chbFigure("nrj-cold-or-hot", (function () {
  var W = 440, H = 300, L = 48, R = 424, TOP = 40, FOOT = 206, BAR = 262;

  function parts(v, w) {
    var keep = 1 - v.back / 100;
    return { warm: 0.00418 * (v.temp - 20) / w * keep, stir: 0.0036 * v.hours / w, dry: 2.59 * (1 - w) / w * keep };
  }
  function sum(p) { return p.warm + p.stir + p.dry; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = parts(v, v.strength / 100);
      return { warm: p.warm, stir: p.stir, dry: p.dry, total: sum(p), say: p.dry >= p.stir ? "dry" : "stir" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", old = { temp: 20, hours: 48, back: 0 }, most = Math.max(40, 1.05 * m.total),
        step = most > 100 ? 50 : most > 50 ? 20 : 10, high = Math.ceil(most / step) * step, i, x, y,
        out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function px(w) { return L + (R - L) * w / 50; }
      function py(e) { return FOOT - (FOOT - TOP) * e / high; }
      function curve(u) {
        var d = "", k, w, e;
        for (k = 0; k <= 196; k++) {
          w = 1 + k / 4;
          e = sum(parts(u, w / 100));
          if (e <= high) { d += (d ? "L" : "M") + t.f2(px(w)) + " " + t.f2(py(e)); }
        }
        return d;
      }
      for (i = 0; i <= high; i += step) {
        y = t.f2(py(i));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= 50; i += 10) {
        out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + R + '" y2="' + FOOT + '"/>');
      out.push('<path class="ref" d="' + curve(old) + '"/>');
      out.push('<path class="path" d="' + curve(v) + '"/>');
      out.push('<circle class="dot-a" cx="' + t.f2(px(v.strength)) + '" cy="' + t.f2(py(m.total)) + '" r="4.5"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "MJ cho 1 kg sản phẩm khô (nét đứt: 20 °C, 48 giờ)" : "MJ for 1 kg of dry product (broken line: 20 °C, 48 hours)") + "</text>");
      out.push('<text class="lab" x="' + t.f2((L + R) / 2) + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "phần trăm sản phẩm trong hỗn hợp" : "percent of product in the mixture") + "</text>");
      x = L;
      [["warm", "#b91c1c"], ["stir", "#1f6fb8"], ["dry", "#e8a5a5"]].forEach(function (b) {
        var wide = (R - L) * m[b[0]] / Math.max(m.total, 1e-9);
        out.push('<rect x="' + t.f2(x) + '" y="' + (BAR - 9) + '" width="' + t.f2(wide) + '" height="18" fill="' + b[1] + '"/>');
        x += wide;
      });
      out.push('<text class="lab" x="' + L + '" y="' + (BAR + 26) + '" text-anchor="start">'
        + (vi ? "tổng chia thành: làm ấm (đỏ), khuấy (xanh), sấy (hồng)" : "the sum divided: warm (red), stir (blue), dry (pink)") + "</text>");
      return out.join("");
    },
  };
})());
