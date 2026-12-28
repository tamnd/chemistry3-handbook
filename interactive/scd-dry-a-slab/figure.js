/* T2, chapter 11: the water inside a slab that dries at its upper side only. The time is in clocks L^2/2D, and the wind is the resistance of
   the inside by that of the air (the Biot number). A sum of waves, one for each root of b tan b = wind. */
chbFigure("scd-dry-a-slab", (function () {
  var W = 440, H = 280, L = 48, R = 424, TOP = 34, FOOT = 226, N = 24;

  function waves(bi, clocks) {
    var all = [], n, k, a, b, m;
    for (n = 0; n < N; n++) {
      a = n * Math.PI; b = (n + 0.5) * Math.PI;
      for (k = 0; k < 70; k++) {
        m = (a + b) / 2;
        if ((m * Math.sin(m) - bi * Math.cos(m)) * (n % 2 ? -1 : 1) < 0) { a = m; } else { b = m; }
      }
      b = (a + b) / 2;
      all.push([b, 4 * Math.sin(b) / (2 * b + Math.sin(2 * b)) * Math.exp(-b * b * clocks / 2)]);
    }
    return all;
  }
  function at(all, z) { return all.reduce(function (s, w) { return s + w[1] * Math.cos(w[0] * z); }, 0); }
  function mean(all) { return all.reduce(function (s, w) { return s + w[1] * Math.sin(w[0]) / w[0]; }, 0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var all = waves(v.wind, v.time), left = mean(all), skin = at(all, 1);
      return { left: 100 * left, skin: 100 * skin, closed: 100 * at(all, 0), say: left < 0.05 ? "done" : skin > 0.5 * left ? "air" : "inside" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = waves(v.wind, v.time), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, d = "", y;
      function px(z) { return L + (R - L) * z; }
      function py(u) { return FOOT - (FOOT - TOP) * Math.min(1, Math.max(0, u)); }
      for (i = 0; i <= 100; i++) { d += (i ? "L" : "M") + t.f2(px(i / 100)) + " " + t.f2(py(at(all, i / 100))); }
      out.push('<path class="fill-soft" d="' + d + "L" + R + " " + FOOT + "L" + L + " " + FOOT + 'Z"/>');
      for (i = 0; i <= 100; i += 50) {
        y = py(i / 100);
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + (y + 4) + '" text-anchor="end">' + i + " %</text>");
      }
      out.push('<path class="path" d="' + d + '"/>');
      out.push('<line class="ref" x1="' + L + '" y1="' + t.f2(py(m.left / 100)) + '" x2="' + R + '" y2="' + t.f2(py(m.left / 100)) + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "nước còn có thể ra (nét đứt: trung bình)" : "water that can still leave (broken line: the mean)") + "</text>");
      out.push('<text class="lab" x="' + L + '" y="' + (FOOT + 18) + '" text-anchor="start">' + (vi ? "mặt kín" : "closed side") + "</text>");
      out.push('<text class="lab" x="' + R + '" y="' + (FOOT + 18) + '" text-anchor="end">' + (vi ? "mặt ngoài, có gió" : "skin, in the wind") + "</text>");
      return out.join("");
    },
  };
})());
