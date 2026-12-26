/* T2, chapter 6: a bed of sand with water from below. The pressure rises until it carries the weight; then the bed grows instead. */
chbFigure("pum-bed-lifts", (function () {
  var W = 440, H = 290, L = 40, R = 272, FOOT = 238, TOP = 48, EPS = 0.42, D = 0.5e-3, RHO = 998.2, ETA = 1.0016e-3, WEIGHT = (1 - EPS) * (2650 - RHO) * 9.81 / 1000;

  function px(u) { return L + (R - L) * u / 8; }
  function py(p) { return FOOT - (FOOT - TOP) * p / 12; }
  function ergun(u, e) { return (150 * ETA * (1 - e) * (1 - e) * u / D / D + 1.75 * RHO * (1 - e) * u * u / D) / (e * e * e) / 1000; }
  function lift(mm) {                                                         /* pressure in kPa, height in m, at a speed in mm/s */
    var u = mm / 1000, p = ergun(u, EPS), lo = EPS, hi = 0.99, k, e;
    if (p <= WEIGHT) { return [p, 1]; }
    for (k = 0; k < 60; k++) { e = (lo + hi) / 2; if (ergun(u, e) * (1 - EPS) / (1 - e) > WEIGHT) { lo = e; } else { hi = e; } }
    return [WEIGHT, (1 - EPS) / (1 - lo)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = lift(v.u);
      return { push: a[0], height: a[1], say: a[1] === 1 ? "lies" : a[1] < 1.03 ? "begins" : "floats" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, a = lift(v.u), line = "", free = a[1] - 1, x, y, long;
      [0, 3, 6, 9, 12].forEach(function (p) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(p)) + '" x2="' + R + '" y2="' + t.f2(py(p)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(p) + 4) + '" text-anchor="end">' + p + "</text>");
      });
      for (i = 0; i <= 8; i += 2) { out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + i + "</text>"); }
      out.push('<path class="axis" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<line class="ref" x1="' + L + '" y1="' + t.f2(py(WEIGHT)) + '" x2="' + R + '" y2="' + t.f2(py(WEIGHT)) + '"/>');
      for (i = 0; i <= 80; i++) { line += (i ? "L" : "M") + t.f2(px(i / 10)) + " " + t.f2(py(lift(i / 10)[0])); }
      out.push('<path class="path" d="' + line + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(px(v.u)) + '" cy="' + t.f2(py(a[0])) + '"/>');
      out.push('<text class="lab" x="6" y="24" text-anchor="start">' + (vi ? "áp suất ở đáy, kPa" : "pressure below in kPa") + "</text>");
      out.push('<text class="lab" x="' + ((L + R) / 2) + '" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "tốc độ, mm/s" : "speed in mm/s") + "</text>");
      out.push('<text class="lab" x="' + (R - 4) + '" y="' + t.f2(py(WEIGHT) + 18) + '" text-anchor="end">' + (vi ? "trọng lượng của lớp hạt" : "the weight of the bed") + "</text>");
      out.push('<rect class="fill-soft" x="318" y="60" width="84" height="172"/>');
      for (k = 0; k < 13; k++) {                                               /* 1 m of bed is 130 high; row k keeps its share of the height */
        for (i = 0; i < 7 - (k % 2); i++) {
          x = 324.5 + 12.2 * i + 6 * (k % 2) + free * 9 * Math.sin(3 * i + 2 * k + 5 * v.u) * (k > 0 && i > 0 && i < 6 - (k % 2) ? 1 : 0);
          y = 232 - 5 - 10 * k * a[1] + free * 6 * Math.sin(5 * i + 3 * k + 4 * v.u) * (k > 0 && k < 12 ? 1 : 0);
          out.push('<circle class="dot" fill-opacity="0.7" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="5"/>');
        }
      }
      out.push('<path class="glass" d="M318 48V234M402 48V234"/><path class="ref" d="M318 234H402"/>');
      out.push('<path class="muted" d="M402 102H410"/><text class="num" x="413" y="106" text-anchor="start">1 m</text>');
      long = 2.5 * v.u;
      if (v.u > 0) {
        [338, 360, 382].forEach(function (q) {
          out.push('<path class="force" d="M' + q + " " + t.f2(246 + long) + "V244M" + (q - 4) + " 246L" + q + " 238L" + (q + 4) + ' 246Z"/>');
        });
      }
      out.push('<text class="lab" x="360" y="282" text-anchor="middle">' + (vi ? "nước" : "water") + "</text>");
      return out.join("");
    },
  };
})());
