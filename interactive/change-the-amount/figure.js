/* P5, chapter 13: the temperature of the last stop around 667 cm⁻¹ for an amount of carbon dioxide that the reader chooses. The small model of figs/P5/_p5_13.py: one band with even wings, a shadow
   that grows with the pressure, and the standard atmosphere. The pale curve belongs to 280 ppm. */
chbFigure("change-the-amount", (function () {
  var W = 420, H = 292, X0 = 46, X1 = 408, Y0 = 236, YT = 50, A = 547, Z = 787, LOW = 205, TOP = 295, MID = 667, STEP = 11.5, GROUND = 288.15;
  var BLUE = "#1D4ED8", RED = "#BE123C";

  function depth(ppm, off) { return 1.5 * 110 * Math.exp(-Math.abs(off) / STEP) * ppm * 1e-6 * 44.01 / 28.97 * 101325 * 101325 / (2 * 9.81 * 50000); }
  function edge(ppm) { return STEP * Math.log(depth(ppm, 0)); }
  /* the height in km and the temperature in K where the pressure is p hPa */
  function at(p) {
    var t, z;
    t = 288.15 * Math.pow(p / 1013.25, 1 / 5.25588);
    if (t >= 216.65) return [(288.15 - t) / 6.5, t];
    z = 11 + Math.log(226.321 / p) * 8.314462 * 216.65 / (9.80665 * 28.9644);
    if (z <= 20) return [z, 216.65];
    t = 216.65 * Math.pow(p / 54.7489, -1 / 34.1632);
    if (t <= 228.65) return [20 + t - 216.65, t];
    t = 228.65 * Math.pow(p / 8.68019, -1 / 12.2011);
    return [32 + (t - 228.65) / 2.8, t];
  }
  function stop(ppm, off) { var d = depth(ppm, off); return d <= 1 ? [0, GROUND] : at(1013.25 / Math.sqrt(d)); }
  function X(n) { return X0 + (X1 - X0) * (n - A) / (Z - A); }
  function Y(k) { return Y0 - (Y0 - YT) * (k - LOW) / (TOP - LOW); }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '"' + (more || "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function curve(ppm, f2) {
    var d = "", n;
    for (n = A; n <= Z; n += 0.5) d += (d ? "L" : "M") + f2(X(n)) + " " + f2(Y(stop(ppm, n - MID)[1]));
    return d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var m = stop(v.ppm, 0), s = stop(v.ppm, 60);
      return { wide: 2 * edge(v.ppm), high: m[0], bottom: m[1], flank: s[1], say: v.ppm < 200 ? "little" : v.ppm < 800 ? "now" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", e = edge(v.ppm), y = Y(292), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n, d = curve(v.ppm, t.f2);
      out.push('<path fill="' + BLUE + '" fill-opacity="0.14" d="' + d + 'Z"/>');
      out.push('<path fill="none" stroke="#6B7280" stroke-opacity="0.75" stroke-width="1.4" stroke-dasharray="4 3" d="' + curve(280, t.f2) + '"/>');
      out.push('<path fill="none" stroke="' + BLUE + '" stroke-width="2.4" d="' + d + '"/>');
      out.push('<path fill="none" stroke="' + RED + '" stroke-width="1.5" d="M' + t.f2(X(MID - e)) + " " + t.f2(y) + "H" + t.f2(X(MID + e)) + "M" + t.f2(X(MID - e)) + " " + t.f2(y - 4) + "v8M" + t.f2(X(MID + e)) + " " + t.f2(y - 4) + 'v8"/>');
      out.push(text("lab", X(MID), Y(280), t.num(2 * e, 0) + " cm⁻¹", "middle", ' style="fill:' + RED + '"'));
      out.push('<path class="axis" d="M' + X0 + " " + (YT - 6) + "V" + Y0 + "H" + X1 + '"/>');
      for (n = 567; n <= 767; n += 50) out.push('<path class="tick" d="M' + t.f2(X(n)) + " " + Y0 + 'v4"/>', text("num", X(n), Y0 + 15, String(n)));
      for (n = 220; n <= 280; n += 20) out.push('<path class="tick" d="M' + X0 + " " + t.f2(Y(n)) + 'h-4"/>', text("num", X0 - 7, Y(n) + 4, String(n), "end"));
      out.push(text("lab", X1, Y0 + 32, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹", "end"), text("lab", 8, Y0 + 48, vi ? "nét đứt: 280 ppm" : "dashed: 280 ppm", "start"));
      out.push(text("lab", 8, 34, vi ? "nhiệt độ của chặng cuối, K" : "temperature of the last stop, K", "start"), text("lab", 8, 17, t.num(v.ppm, 0) + " ppm", "start", ' style="font-size:16px"'));
      return out.join("");
    },
  };
})());
