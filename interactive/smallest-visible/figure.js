/* P5, chapter 14: one line in the noise. The reader chooses the height of the line and the number of measurements that are averaged. The noise is a fixed row, so that everybody sees the same picture.
   The still picture is figs/P5/p5-14-smallest-visible.py. */
chbFigure("smallest-visible", (function () {
  var W = 420, H = 270, X0 = 44, X1 = 406, Y0 = 220, YT = 46, LOW = -3.5, TOP = 9, N = 61;
  var BLUE = "#1D4ED8", RED = "#BE123C";
  var DICE = (function () {
    var s = 20261228, a = [], i, u, w;
    function next() { s = (s * 16807) % 2147483647; return s / 2147483647; }
    for (i = 0; i < N; i++) { u = next(); w = next(); a.push(Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * w)); }
    return a;
  })();

  /* share of a normal scatter below z */
  function below(z) {
    var x = z / Math.SQRT2, term = x, sum = x, k;
    if (z > 7) return 1;
    if (z < -7) return 0;
    for (k = 1; k < 200; k++) { term *= -x * x / k; sum += term / (2 * k + 1); }
    return 0.5 + sum / Math.sqrt(Math.PI);
  }
  function X(i) { return X0 + (X1 - X0) * i / (N - 1); }
  function Y(h) { return Y0 - (Y0 - YT) * (h - LOW) / (TOP - LOW); }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ratio = v.high * Math.sqrt(v.times), found = 100 * below(ratio - 3);
      return { limit: 3 / Math.sqrt(v.times), ratio: ratio, found: found, say: v.high === 0 ? "none" : found < 20 ? "hidden" : found < 90 ? "often" : "sure" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, k, d = "", s = 1 / Math.sqrt(v.times);
      for (i = 0; i < N; i++) d += (d ? "L" : "M") + t.f2(X(i)) + " " + t.f2(Y(v.high * Math.exp(-0.5 * Math.pow((i - 30) / 2.2, 2)) + s * DICE[i]));
      out.push('<path fill="none" stroke="' + RED + '" stroke-width="1.5" stroke-dasharray="5 3" d="M' + X0 + " " + t.f2(Y(m.limit)) + "H" + X1 + '"/>');
      out.push('<path fill="none" stroke="' + BLUE + '" stroke-width="1.8" d="' + d + '"/>');
      out.push('<path class="axis" d="M' + X0 + " " + (YT - 6) + "V" + Y0 + "H" + X1 + '"/>');
      for (k = 0; k <= 9; k += 3) out.push('<path class="tick" d="M' + X0 + " " + t.f2(Y(k)) + 'h-4"/>', text("num", X0 - 7, Y(k) + 4, String(k), "end"));
      out.push('<path fill="none" stroke="' + BLUE + '" stroke-width="1.5" d="M' + t.f2(X(30)) + " " + (Y0 - 4) + "v-12m-4 5l4 -5l4 5" + '"/>');
      out.push(text("lab", 8, 18, vi ? "ánh sáng bị thiếu; 1 là nhiễu của một lần đo" : "missing light; 1 is the noise of one measurement", "start"));
      out.push(text("lab", X1, Y0 + 18, vi ? "số sóng, không có thang" : "wavenumber, without a scale", "end"));
      out.push(text("lab", 8, Y0 + 38, vi ? "nét đứt: ba lần nhiễu" : "dashed: three times the noise", "start", RED));
      return out.join("");
    },
  };
})());
