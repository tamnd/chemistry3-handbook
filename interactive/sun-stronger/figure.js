/* E2, chapter 4: the ozone layer of Chapman's four reactions for another sun; see figure.yaml. The calculation is that of `chapman` in
   figs/E2/_e2_04.py: the light comes down through the standard atmosphere slice by slice, and in each slice ozone has its steady amount.
   LIGHT is data/E2/ozone-light with its 158 bands of colour joined to 34. A row is: 1 for the hard light below 242 nm, photons in 1 cm2 and
   1 s, and the cross sections in cm2 of oxygen, of ozone at 203 K and of ozone at 273 K. */
chbFigure("sun-stronger", (function () {
  var LIGHT = [
    [1, 1.74e11, 4.61e-24, 8.11e-19, 8.11e-19], [1, 2.1e11, 5.03e-24, 7.99e-19, 7.99e-19], [1, 2.38e11, 5.46e-24, 7.86e-19, 7.86e-19],
    [1, 2.975e12, 7.155e-24, 6.024e-19, 6.024e-19], [1, 1.646e12, 8.098e-24, 4.223e-19, 4.223e-19], [1, 1.15e12, 8.17e-24, 3.69e-19, 3.69e-19],
    [1, 1.27e12, 8.13e-24, 3.3e-19, 3.3e-19], [1, 1.52e12, 8.01e-24, 3.26e-19, 3.26e-19], [1, 1.78e12, 7.84e-24, 3.26e-19, 3.26e-19],
    [1, 2.2e12, 7.63e-24, 3.51e-19, 3.51e-19], [1, 2.69e12, 7.33e-24, 4.11e-19, 4.11e-19], [1, 4.54e12, 6.99e-24, 4.84e-19, 4.84e-19],
    [1, 7.14e12, 6.45e-24, 6.26e-19, 6.26e-19], [1, 8.35e12, 5.81e-24, 8.57e-19, 8.57e-19], [1, 8.39e12, 5.23e-24, 1.17e-18, 1.17e-18],
    [1, 1.08e13, 4.71e-24, 1.52e-18, 1.52e-18], [1, 1.18e13, 4.26e-24, 1.97e-18, 1.97e-18], [1, 1.6e13, 3.8e-24, 2.55e-18, 2.55e-18],
    [1, 1.34e13, 3.35e-24, 3.24e-18, 3.24e-18], [1, 1.41e13, 2.9e-24, 4e-18, 4e-18], [1, 1.57e13, 2.45e-24, 4.83e-18, 4.83e-18],
    [1, 1.38e13, 2.05e-24, 5.79e-18, 5.79e-18], [1, 1.6e13, 1.69e-24, 6.86e-18, 6.86e-18], [1, 1.45e13, 1.3e-24, 7.97e-18, 7.97e-18],
    [0, 2.2e13, 9.3e-25, 9e-18, 9e-18], [0, 7.063e14, 0, 8.014e-18, 8.056e-18], [0, 3.67e14, 0, 2.119e-18, 2.196e-18],
    [0, 1.01e15, 0, 6.56e-19, 6.95e-19], [0, 4.23e14, 0, 1.66e-19, 1.85e-19], [0, 1.039e15, 0, 6.398e-20, 7.292e-20],
    [0, 1.288e15, 0, 1.468e-20, 1.794e-20], [0, 5.96e16, 0, 7.43e-22, 7.841e-22], [0, 8.056e16, 0, 3.378e-21, 3.378e-21],
    [0, 7.968e16, 0, 4.338e-22, 4.338e-22]
  ];
  var W = 460, H = 300, X0 = 44, X1 = 300, Y0 = 250, Y1 = 30, MOST = 12, LOW = 10, TOP = 50, STEP = 0.5, EX = 430, EY = 236;
  var RED = "#BE123C", GREY = "#6B7280", SUN = "#D97706", VIOLET = "#6D28D9", BLUE = "#1D4ED8";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }

  // The standard atmosphere: the temperature in K and the pressure in Pa at the height z in km.
  function air(z) {
    var S = [[0, -6.5], [11, 0], [20, 1], [32, 2.8], [47, 0], [51, -2.8], [71, 0]], h = 6356.766 * z / (6356.766 + z), T = 288.15, p = 101325, c = 34.1632, i, d, s;
    for (i = 0; i < 6; i++) {
      d = Math.min(h, S[i + 1][0]) - S[i][0];
      if (d <= 0) break;
      s = S[i][1];
      if (s) { p *= Math.pow(T / (T + s * d), c / s); T += s * d; } else p *= Math.exp(-c * d / T);
    }
    return { T: T, p: p };
  }

  // The layer from 70 km down: rows [height in km, ozone in 1 cm3], the column in DU and the height of the hill.
  function layer(hard, high) {
    var mu = Math.sin(high * Math.PI / 180), above = 0, n = 1e6, out = [], z, k, i, a, M, O2, o2, warm, j1, j3, left, b, s, next, best = 1;
    for (z = 70; z >= 0; z -= STEP) {
      a = air(z); M = a.p / (1.380649e-23 * a.T) * 1e-6; O2 = 0.2095 * M;
      o2 = 0.2095 * a.p / (4.8096e-26 * 9.80665) * 1e-4;                                    // molecules of oxygen over 1 cm2
      warm = Math.max(0, Math.min(1, (a.T - 203) / 70));
      for (k = 0; k < 40; k++) {
        j1 = j3 = 0;
        for (i = 0; i < LIGHT.length; i++) {
          b = LIGHT[i]; s = b[3] + warm * (b[4] - b[3]);
          left = b[1] * (b[0] ? hard : 1) * Math.exp(-(b[2] * o2 + s * (above + n * STEP * 5e4)) / mu);
          j1 += left * b[2]; j3 += left * s;
        }
        next = O2 * Math.sqrt(j1 * 6.0e-34 * Math.pow(a.T / 300, -2.3) * M / (j3 * 8.0e-12 * Math.exp(-2060 / a.T)));
        if (Math.abs(next - n) < 1e-4 * n) break;
        n = (n + next) / 2;
      }
      n = next; above += n * STEP * 1e5; out.push([z, n]);
    }
    for (i = 1; i < out.length - 1; i++) if (out[i][1] > out[best][1]) best = i;
    a = out[best - 1][1]; b = out[best][1]; s = out[best + 1][1];                          // the top of a parabola through three points
    return { rows: out, column: above / 2.687e16, hill: out[best][0] + STEP * (s - a) / (a - 2 * b + s) / 2, most: b };
  }
  var TODAY = layer(1, 90);
  function px(n) { return X0 + (X1 - X0) * n / MOST; }
  function py(z) { return Y0 - (Y0 - Y1) * (z - LOW) / (TOP - LOW); }
  function curve(x, f2) {
    return x.rows.filter(function (r) { return r[0] >= LOW && r[0] <= TOP; }).map(function (r, i) { return (i ? "L" : "M") + f2(px(r[1] / 1e12)) + " " + f2(py(r[0])); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var hard = Math.pow(2, v.twice), x = layer(hard, v.high);
      return { hard: hard, column: x.column, hill: x.hill, way: 1 / Math.sin(v.high * Math.PI / 180), layer: x,
        say: v.twice === 0 ? (v.high === 90 ? "today" : "low") : v.high === 90 ? (v.twice > 0 ? "more" : "less") : "both" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, a = v.high * Math.PI / 180, x, y;
      for (k = 0; k <= MOST; k += 4) out += '<line class="tick" x1="' + px(k) + '" y1="' + Y0 + '" x2="' + px(k) + '" y2="' + (Y0 + 4) + '"/>' + text(px(k), Y0 + 17, t.num(k, 0));
      for (k = LOW; k <= TOP; k += 10) out += '<line class="tick" x1="' + (X0 - 4) + '" y1="' + py(k) + '" x2="' + X0 + '" y2="' + py(k) + '"/>' + text(X0 - 8, py(k) + 4, t.num(k, 0), "end");
      out += '<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      out += '<path fill="none" stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' d="' + curve(TODAY, t.f2) + '"/>';
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", BLUE) + ' d="' + curve(m.layer, t.f2) + '"/>';
      x = px(m.layer.most / 1e12); y = py(m.hill);
      out += '<line stroke-width="1.2" stroke-dasharray="2 3" ' + ink("stroke", RED) + ' x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '"/>';
      out += '<circle r="4.5" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>';
      out += '<line stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' x1="186" y1="44" x2="208" y2="44"/>' + text(213, 48, vi ? "hôm nay, trên đỉnh" : "today, overhead", "start");
      out += text(8, 18, vi ? "độ cao, km" : "height, km", "start") + text(X1, 292, vi ? "ozone, 10¹² phân tử trong 1 cm³" : "ozone, 10¹² molecules in 1 cm³", "end");
      // the sky at the right: the sun, and the way of its light through a layer to the eye
      out += '<rect x="316" y="' + (EY - 20) + '" width="138" height="12" fill="' + RED + '" fill-opacity="0.2"/>';
      out += '<line class="axis" x1="316" y1="' + EY + '" x2="454" y2="' + EY + '"/>';
      function on(d) { return [EX - Math.cos(a) * d, EY - Math.sin(a) * d]; }
      function ray(p, q, hex, w) { return '<line stroke-width="' + w + '" ' + ink("stroke", hex) + ' x1="' + t.f2(p[0]) + '" y1="' + t.f2(p[1]) + '" x2="' + t.f2(q[0]) + '" y2="' + t.f2(q[1]) + '"/>'; }
      out += ray(on(112), on(0), VIOLET, 1.4) + ray(on(20 / Math.sin(a)), on(8 / Math.sin(a)), VIOLET, 4.5);
      out += '<circle r="9" ' + ink("fill", SUN) + ' cx="' + t.f2(on(112)[0]) + '" cy="' + t.f2(on(112)[1]) + '"/>';
      out += text(385, 60, vi ? "đường qua lớp ozone" : "way through the layer") + text(385, 80, vi ? "dài gấp " + t.num(m.way, 1) + " lần" : t.num(m.way, 1) + " times as long");
      return out + text(385, 256, vi ? "không theo tỉ lệ" : "not to scale");
    },
  };
})());
