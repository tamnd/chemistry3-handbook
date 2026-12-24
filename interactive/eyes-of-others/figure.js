/* F5, chapter 4: one plot with three curves as the usual eye sees it, as another eye sees it, and in grey. The matrices are those of
   Machado, Oliveira and Fernandes 2009, for the whole and for the half change. The still twin is figs/F5/f5-04-colour.py. */
chbFigure("eyes-of-others", (function () {
  var W = 480, H = 250, RATES = [0.006, 0.016, 0.045], SETS = [["#C00000", "#008000", "#1D4ED8"], ["#111111", "#E69F00", "#0072B2"]];
  var EYES = [
    [0.547494, 0.607765, -0.155259, 0.181692, 0.781742, 0.036566, -0.01041, 0.027275, 0.983136],
    [0.367322, 0.860646, -0.227968, 0.280085, 0.672501, 0.047413, -0.01182, 0.04294, 0.968881],
    [0.458064, 0.679578, -0.137642, 0.092785, 0.846313, 0.060902, -0.007494, -0.016807, 1.024301],
    [0.152286, 1.052583, -0.204868, 0.114503, 0.786281, 0.099216, -0.003882, -0.048116, 1.051998]];
  var NAMES = { en: ["green cone weak", "no green cone", "red cone weak", "no red cone"], vi: ["nón lục yếu", "thiếu nón lục", "nón đỏ yếu", "thiếu nón đỏ"] };

  function light(hex) {                                    // the shares of red, green and blue light
    return [1, 3, 5].map(function (k) { var s = parseInt(hex.slice(k, k + 2), 16) / 255; return s <= 0.04045 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4); });
  }
  function seen(c, m) {
    return [0, 1, 2].map(function (i) { return Math.min(1, Math.max(0, m[3 * i] * c[0] + m[3 * i + 1] * c[1] + m[3 * i + 2] * c[2])); });
  }
  function hex(c) {
    return "#" + c.map(function (y) { var s = Math.round(255 * (y <= 0.0031308 ? 12.92 * y : 1.055 * Math.pow(y, 1 / 2.4) - 0.055)); return (s < 16 ? "0" : "") + s.toString(16); }).join("");
  }
  function sum(c) { return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; }
  function f(t) { return t > 0.008856 ? Math.pow(t, 1 / 3) : 7.787 * t + 16 / 116; }
  function lab(c) {
    var x = f((0.4124 * c[0] + 0.3576 * c[1] + 0.1805 * c[2]) / 0.95047), y = f(sum(c)), z = f((0.0193 * c[0] + 0.1192 * c[1] + 0.9505 * c[2]) / 1.08883);
    return [116 * y - 16, 500 * (x - y), 200 * (y - z)];
  }
  function nearest(list) {
    var best = 1e9;
    list.forEach(function (a, i) { list.slice(i + 1).forEach(function (b) { best = Math.min(best, Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2])); }); });
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var set = SETS[v.set].map(light), other = nearest(set.map(function (c) { return lab(seen(c, EYES[v.eyes - 1])); }));
      var grey = nearest(set.map(function (c) { return [lab(c)[0], 0, 0]; }));
      return { other: other, grey: grey, say: v.set === 1 ? "clear" : other < 15 ? "lost" : "weak" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', set = SETS[v.set].map(light);
      var looks = [function (c) { return c; }, function (c) { return seen(c, EYES[v.eyes - 1]); }, function (c) { var y = sum(c); return [y, y, y]; }];
      var heads = [vi ? "mắt đa số người" : "the usual eye", NAMES[vi ? "vi" : "en"][v.eyes - 1], vi ? "màu xám" : "in grey"];
      looks.forEach(function (look, k) {
        var x0 = 14 + 156 * k, x1 = x0 + 140, y0 = 36, y1 = 200, i, x;
        out += '<rect x="' + x0 + '" y="' + y0 + '" width="140" height="164" fill="#ffffff" stroke="currentColor" stroke-width="1"/>';
        out += '<text x="' + (x0 + 70) + '" y="22" font-size="13" text-anchor="middle" fill="currentColor">' + heads[k] + "</text>";
        for (i = 0; i <= 60; i += 30) {
          x = x0 + 140 * i / 60;
          out += '<path d="M' + x + " " + y1 + 'v5" stroke="currentColor" stroke-width="1"/><text x="' + x + '" y="219" font-size="12" text-anchor="middle" fill="currentColor">' + i + "</text>";
        }
        set.forEach(function (c, j) {
          var d = "";
          for (i = 0; i <= 60; i += 2) d += (i ? "L" : "M") + (x0 + (x1 - x0) * i / 60).toFixed(1) + " " + (y1 - (y1 - y0) * 0.22 * Math.exp(-RATES[j] * i) / 0.23).toFixed(1);
          out += '<path d="' + d + '" fill="none" stroke="' + hex(look(c)) + '" stroke-width="3.4"/>';
        });
      });
      return out + '<text x="240" y="242" font-size="13" text-anchor="middle" fill="currentColor">' + (vi ? "thời gian, s" : "time in s") + "</text>";
    },
  };
})());
