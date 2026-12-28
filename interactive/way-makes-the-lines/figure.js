/* P5, chapter 12: one line of hydrogen chloride and its twin, from a signal that you cut off after a way that you choose. */
chbFigure("way-makes-the-lines", (function () {
  // Places of plyler1960, heights and width as in figs/P5/_p5_12.py. LOST is the light that the gas takes, every 0.02 1/cm from 2914 to 2936.
  var LINES = [[2925.91, 0.8103], [2923.74, 0.2592]], WIDE = 0.15, FIRST = 2914, STEP = 0.02, N = 1100, LOST = [], i;
  var ORANGE = "#C2410C", GREY = "#6B7280", X0 = 56, X1 = 524, Y0 = 232, Y1 = 40;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function line(x1, y1, x2, y2, hex, wide, dash) { return '<line x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function words(x, y, s, side, bold) { return '<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '">' + s + "</text>"; }
  function path(points, hex, wide, dash) { return '<path fill="none" d="M' + points.map(function (q) { return q[0].toFixed(1) + " " + q[1].toFixed(1); }).join("L") + '" stroke-width="' + wide + '"' + (dash ? ' stroke-dasharray="4 3"' : "") + " " + ink("stroke", hex) + "/>"; }
  function say(v, digits, vi) { var s = v.toFixed(digits); return vi ? s.replace(".", ",") : s; }
  for (i = 0; i <= N; i++) {
    LOST.push(1 - Math.pow(10, -LINES.reduce(function (s, q) { var u = 2 * (FIRST + i * STEP - q[0]) / WIDE; return s + q[1] / (1 + u * u); }, 0)));
  }
  // The window of a soft end after the way L, for the distance u.
  function win(u, L) {
    var z = 2 * u * L;
    if (Math.abs(z) < 1e-6) { return L; }
    if (Math.abs(Math.abs(z) - 1) < 1e-6) { return L / 2; }
    return L * Math.sin(Math.PI * z) / (Math.PI * z) / (1 - z * z);
  }
  function seen(nu, L) {
    var s = 0, k;
    for (k = 0; k <= N; k++) { s += LOST[k] * win(FIRST + k * STEP - nu, L); }
    return -Math.log(1 - s * STEP) / Math.LN10;
  }
  function x(nu) { return X0 + (X1 - X0) * (nu - 2921) / 8; }
  function y(a) { return Y0 - (Y0 - Y1) * a / 0.45; }
  return {
    view: "0 0 540 290",
    model: function (v) {
      return { sharp: 1 / v.way, readings: Math.round(15798 * v.way), top: seen(LINES[0][0], v.way), say: v.way < 0.6 ? "one" : v.way < 1.2 ? "begin" : v.way < 2.6 ? "two" : "thin" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], a = [], k;
      for (k = 0; k <= 4; k++) { out.push(line(X0, y(k / 10), X1, y(k / 10), GREY, 0.4), words(X0 - 8, y(k / 10) + 4, k ? say(k / 10, 1, vi) : "0", "end")); }
      for (k = 0; k <= 4; k++) { out.push(line(x(2921 + 2 * k), Y0, x(2921 + 2 * k), Y0 + 5, GREY, 1.2), words(x(2921 + 2 * k), Y0 + 19, String(2921 + 2 * k), "middle")); }
      out.push(line(X0, Y0, X1, Y0, GREY, 1.4), line(X0, Y0, X0, Y1, GREY, 1.4));
      LINES.forEach(function (q, j) { out.push(line(x(q[0]), Y0, x(q[0]), Y1 + (j ? 90 : 6), GREY, 1, true)); });
      out.push(words(x(LINES[1][0]) - 8, Y1 + 102, vi ? "chlorine 37" : "chlorine 37", "end"), words(x(LINES[0][0]) + 8, Y1 + 16, vi ? "chlorine 35" : "chlorine 35", "start"));
      for (k = 0; k <= 200; k++) { a.push([x(2921 + k / 25), y(seen(2921 + k / 25, v.way))]); }
      out.push(path(a, ORANGE, 2.4));
      out.push(words(14, 22, vi ? "độ hấp thụ" : "absorbance", "start"));
      out.push(words(X1, 280, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹", "end"));
      out.push(words(X1, 22, (vi ? "tín hiệu dài " : "signal up to ") + say(v.way, 1, vi) + " cm", "end", true));
      return out.join("");
    }
  };
})());
