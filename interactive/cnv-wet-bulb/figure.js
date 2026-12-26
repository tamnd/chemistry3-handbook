/* T2, chapter 5: the wet cloth. Heat comes from the air, and vapour takes heat away. The cloth stops where the two lines cross.
   The numbers are those of figs/T2/_t2_05.py (heat_in, heat_out and wet). */
chbFigure("cnv-wet-bulb", (function () {
  var W = 440, H = 270, X0 = 54, X1 = 424, Y0 = 210, Y1 = 58, TMAX = 50, FMAX = 1200, HEAT = 40, CP = 1006, FACTOR = 0.898;

  function pressure(t) { return 0.61121 * Math.exp((18.678 - t / 234.5) * t / (257.14 + t)); }
  function humidity(p) { return 0.622 * p / (101.325 - p); }
  function goesIn(t, tw) { return HEAT * (t - tw); }
  function goesOut(tw, t, rh) { return HEAT / (CP * FACTOR) * (2.501e6 - 2360 * tw) * (humidity(pressure(tw)) - humidity(rh * pressure(t))); }
  function wet(t, rh) {
    var lo = -10, hi = t, i, m;
    for (i = 0; i < 60; i++) { m = (lo + hi) / 2; if (goesIn(t, m) > goesOut(m, t, rh)) { lo = m; } else { hi = m; } }
    return (lo + hi) / 2;
  }
  function px(t) { return X0 + (X1 - X0) * t / TMAX; }
  function py(f) { return Y0 - (Y0 - Y1) * f / FMAX; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var tw = wet(v.air, v.damp / 100), flux = goesIn(v.air, tw);
      return { cloth: tw, flux: flux, say: v.damp > 99.5 ? "full" : tw > 31 ? "body" : v.air - tw > 12 ? "dry" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, a, b, f, run = [], tw = m.cloth;
      for (k = 0; k <= 5; k++) {
        out.push('<line class="grid" x1="' + px(10 * k) + '" y1="' + Y0 + '" x2="' + px(10 * k) + '" y2="' + Y1 + '"/>');
        out.push('<text class="num" x="' + px(10 * k) + '" y="225" text-anchor="middle">' + 10 * k + "</text>");
      }
      for (k = 0; k <= 3; k++) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(py(400 * k)) + '" x2="' + X1 + '" y2="' + t.f2(py(400 * k)) + '"/>');
        out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(py(400 * k) + 4) + '" text-anchor="end">' + 400 * k + "</text>");
      }
      a = Math.max(0, v.air - FMAX / HEAT);
      out.push('<line class="line" x1="' + t.f2(px(a)) + '" y1="' + t.f2(py(goesIn(v.air, a))) + '" x2="' + t.f2(px(v.air)) + '" y2="' + Y0 + '"/>');
      for (b = 0; b <= v.air + 0.001; b += 0.1) {
        f = goesOut(b, v.air, v.damp / 100);
        if (f >= 0 && f <= FMAX) { run.push(t.f2(px(b)) + " " + t.f2(py(f))); }
      }
      if (run.length > 1) { out.push('<path class="path" d="M' + run.join("L") + '"/>'); }
      out.push('<line class="line" x1="20" y1="20" x2="44" y2="20"/><text class="lab" x="50" y="24" text-anchor="start">' + (vi ? "nhiệt từ không khí tới" : "heat that comes from the air") + "</text>");
      out.push('<line class="path" x1="20" y1="38" x2="44" y2="38"/><text class="lab" x="50" y="42" text-anchor="start">' + (vi ? "nhiệt mà hơi nước mang đi" : "heat that the vapour takes away") + "</text>");
      out.push('<text class="lab" x="' + X1 + '" y="42" text-anchor="end">W/m²</text>');
      out.push('<line class="ref" x1="' + t.f2(px(tw)) + '" y1="' + t.f2(py(m.flux)) + '" x2="' + t.f2(px(tw)) + '" y2="' + Y0 + '"/>');
      out.push('<circle class="dot" r="5" cx="' + t.f2(px(tw)) + '" cy="' + t.f2(py(m.flux)) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="250" text-anchor="start">' + (vi ? "nhiệt độ của vải, °C" : "temperature of the cloth, °C") + "</text>");
      k = tw.toFixed(1);
      out.push('<text class="lab" x="' + X1 + '" y="250" text-anchor="end">' + (vi ? "dừng ở " + k.replace(".", ",") : "stops at " + k) + " °C</text>");
      return out.join("");
    },
  };
})());
