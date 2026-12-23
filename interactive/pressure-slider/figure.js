/* P4, chapter 9: the opening of N2O5 at the pressure and the temperature of the air at a height; see figure.yaml. */
chbFigure("pressure-slider", (function () {
  var W = 460, H = 250, X0 = 52, X1 = 300, Y0 = 206, Y1 = 30, R = 8.314462618, NA = 6.02214076e23;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function air(km) {                                            // the standard atmosphere: temperature (K) and pressure (Pa)
    var base = 0, t = 288.15, p = 101325, g = 9.80665 * 0.0289644 / R, k, d, now, L = [[11, -6.5], [20, 0], [32, 1], [47, 2.8]];
    for (k = 0; k < 4; k++) {
      d = Math.min(km, L[k][0]) - base;
      now = t + L[k][1] * d;
      p *= L[k][1] === 0 ? Math.exp(-g * d * 1e3 / t) : Math.pow(now / t, -g / (L[k][1] * 1e-3));
      t = now;
      if (km <= L[k][0]) break;
      base = L[k][0];
    }
    return [t, p];
  }

  function at(km) {                                             // the parameters of atkinson2004, page 1591
    var a = air(km), t = a[0], p = a[1], k0 = 1.3e-3 * Math.pow(t / 300, -3.5) * Math.exp(-11000 / t) * NA / 1000;
    var k = 9.7e14 * Math.pow(t / 300, 0.1) * Math.exp(-11080 / t), x = k0 * p / R / t / 1000 / k, f = Math.log10(0.35), n = 0.75 - 1.27 * f;
    var s = x / (1 + x) * Math.pow(10, f / (1 + Math.pow(Math.log10(x) / n, 2)));
    return { p: p / 100, deg: t - 273.15, share: 100 * s, wait: 1 / (k * s) / 3600 };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = at(v.h);
      m.say = v.h <= 2 ? "ground" : v.h < 11 ? "colder" : v.h <= 20 ? "coldest" : "warmer";
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, h, pts = "", y, full, words;
      function px(hours) { return X0 + (X1 - X0) * (Math.log10(hours) + 2) / 7; }     // hours from 0.01 to 100000
      function py(km) { return Y0 - (Y0 - Y1) * km / 40; }
      [["1 min", "1 phút", 1 / 60], ["1 h", "1 giờ", 1], ["1 day", "1 ngày", 24], ["1 year", "1 năm", 8766]].forEach(function (a) {
        out += line("grid", px(a[2]), Y0, px(a[2]), Y1) + text("num", px(a[2]), Y0 + 18, vi ? a[1] : a[0]);
      });
      for (i = 0; i <= 40; i += 10) out += line("grid", X0, py(i), X1, py(i)) + text("num", X0 - 7, py(i) + 4, String(i), "end");
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6) + text("num", X0 - 40, 16, vi ? "độ cao, km" : "height, km", "start") + text("num", X1, Y0 + 36, vi ? "phân tử chờ" : "wait of a molecule", "end");
      for (h = 0; h <= 80; h++) pts += (h ? "L" : "M") + t.f2(px(at(h / 2).wait)) + " " + t.f2(py(h / 2));
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", "#B45309") + ' d="' + pts + '"/><circle r="6.5" ' + ink("fill", "#B45309") + ' cx="' + t.f2(px(m.wait)) + '" cy="' + t.f2(py(v.h)) + '"/>';
      full = Y0 - Y1;
      y = full * m.share / 100;
      out += '<rect x="356" y="' + Y1 + '" width="36" height="' + full + '" fill="none" class="axis"/><g ' + ink("fill", "#0F6868") + '><rect fill-opacity="0.55" x="356" width="36" y="' + t.f2(Y0 - y) + '" height="' + t.f2(y) + '"/></g>';
      out += text("num", 398, Y1 + 8, vi ? "giới hạn" : "limit", "start") + text("lab", 398, Y0 - y + 5, t.num(m.share, 0) + " %", "start");
      words = vi ? "phần của giới hạn" : "share of the limit";
      return out + text("num", 374, Y0 + 18, words);
    },
  };
})());
