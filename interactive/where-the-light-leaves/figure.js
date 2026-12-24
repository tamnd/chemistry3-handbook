/* E2, chapter 6: the last layer, from which light gets out to space, in an air that has only CO2; see figure.yaml. */
chbFigure("where-the-light-leaves", (function () {
  var W = 460, H = 300, LOW = 256, KM = 8, X0 = 58, X1 = 138, GX = 232, STEP = 2.3, RED = "#C2410C", BLUE = "#1D4ED8", PINK = "#BE123C", GREY = "#6B7280";
  var LAYERS = [[0, 288.15, -6.5], [11, 216.65, 0], [20, 216.65, 1], [32, 228.65, 2.8]], K = 1000 * 9.81 * 0.02897 / 8.314;
  function thick(ppm, d) { return 1.5 * 110 * Math.exp(-d / 11.5) * ppm * 1e-6 * 44.01 / 28.97 * 101325 * 101325 / (2 * 9.81 * 50000); }
  function warm(z) { var i = z < 11 ? 0 : z < 20 ? 1 : z < 32 ? 2 : 3; return LAYERS[i][1] + LAYERS[i][2] * (z - LAYERS[i][0]); }
  function height(share) {                                                                       // the height in km where the pressure is this share of the one at the ground
    var i, l, top, down;
    for (i = 0; i < 4; i++) {
      l = LAYERS[i];
      if (i < 3) {
        top = LAYERS[i + 1][0] - l[0];
        down = l[2] === 0 ? Math.exp(-K * top / l[1]) : Math.pow(LAYERS[i + 1][1] / l[1], -K / l[2]);
        if (share < down) { share /= down; continue; }
      }
      return l[0] + (l[2] === 0 ? -Math.log(share) * l[1] / K : l[1] * (Math.pow(share, -l[2] / K) - 1) / l[2]);
    }
  }
  function last(ppm, d) { var a = thick(ppm, d); return a <= 1 ? 0 : height(1 / Math.sqrt(a)); }
  function light(t) { return 1 / (Math.exp(1.4387768775 * 667 / t) - 1); }                       // at 667 per centimetre, up to a factor
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(ppm, f2) { var i, s = ""; for (i = 0; i <= 90; i++) s += (i ? "L" : "M") + f2(GX + STEP * i) + " " + f2(LOW - KM * last(ppm, i)); return s; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = last(v.ppm, v.d), t = warm(z);
      return { z: z, t: t, light: 100 * light(t) / light(288.15), say: z === 0 ? "ground" : z < 11 ? "flank" : z <= 20 ? "level" : "middle" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f2 = t.f2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, y = LOW - KM * m.z, x = GX + STEP * v.d, wide = 1 + 3.5 * m.light / 100, s;
      for (k = 0; k < 28; k++) out += '<rect x="' + X0 + '" y="' + (LOW - KM * (k + 1)) + '" width="' + (X1 - X0) + '" height="' + KM + '" fill="' + RED + '" fill-opacity="' + f2(0.08 + 0.6 * (warm(k + 0.5) - 216.65) / 71.5) + '"/>';
      out += '<line x1="' + (X0 - 8) + '" y1="' + LOW + '" x2="' + (X1 + 8) + '" y2="' + LOW + '" stroke-width="4" ' + ink("stroke", "#92400E") + "/>";
      for (k = 0; k <= 28; k += 7) out += text(X0 - 8, LOW - KM * k + (k ? 4 : -4), k + " km", "end");
      out += text((X0 + X1) / 2, 18, vi ? "không khí" : "the air");
      if (m.z > 0) out += '<line x1="' + X0 + '" y1="' + f2(y) + '" x2="' + X1 + '" y2="' + f2(y) + '" stroke-width="2.5" ' + ink("stroke", BLUE) + "/>";
      for (k = 0, s = ""; k <= 40; k++) s += (k ? "L" : "M") + f2(98 + 5 * Math.sin(k * Math.PI / 5)) + " " + f2(y - (y - 32) * k / 40);
      if (y > 40) out += '<path fill="none" stroke-width="' + f2(wide) + '" ' + ink("stroke", RED) + ' d="' + s + '"/>';
      out += '<path ' + ink("fill", RED) + ' d="M98 22L91 34L105 34Z"/>';
      out += text(X1 + 6, Math.max(38, Math.min(LOW - 5, y + 4)).toFixed(1), Math.round(m.t) + " K", "start");
      out += '<line class="axis" x1="' + GX + '" y1="' + LOW + '" x2="' + (GX + 90 * STEP) + '" y2="' + LOW + '"/><line class="axis" x1="' + GX + '" y1="' + (LOW - 28 * KM) + '" x2="' + GX + '" y2="' + LOW + '"/>';
      for (k = 0; k <= 80; k += 20) out += text(GX + STEP * k, LOW + 16, k);
      out += text(GX + 45 * STEP, LOW + 34, vi ? "cách giữa dải, cm⁻¹" : "distance from the middle, cm⁻¹");
      out += '<path fill="none" stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' d="' + line(280, f2) + '"/><path fill="none" stroke-width="2.6" ' + ink("stroke", PINK) + ' d="' + line(v.ppm, f2) + '"/>';
      out += '<circle cx="' + f2(x) + '" cy="' + f2(y) + '" r="6" ' + ink("fill", BLUE) + "/>";
      return out + text(GX + 200, 44, v.ppm + " ppm", "end") + text(GX + 200, 62, vi ? "nét đứt: 280 ppm" : "dashed: 280 ppm", "end") + text(GX + 200, 24, vi ? "độ cao của lớp cuối cùng" : "height of the last layer", "end");
    }
  };
})());
