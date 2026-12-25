/* A3, chapter 1: one slow wave and the stairs of a converter with 2 to 12 bits on a range of 2 V. See figure.yaml. */
chbFigure("steps-by-bits", (function () {
  var W = 420, H = 260, X0 = 44, X1 = 404, FOOT = 222, HIGH = 30, TOP = 2, BLUE = "#1D4ED8", GREY = "#6B7280";

  function ink(hex) { return "stroke:color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(t) { return X0 + (X1 - X0) * t; }
  function Y(u) { return FOOT - (FOOT - HIGH) * u / TOP; }
  // the signal in volts, t from 0 to 1
  function wave(t) { return 1 + 0.55 * Math.sin(2 * Math.PI * t) + 0.2 * Math.sin(6 * Math.PI * t + 0.6); }
  // the nearest of the levels k * step
  function rounded(u, n) {
    var step = TOP / Math.pow(2, n);
    return step * Math.min(Math.pow(2, n) - 1, Math.floor(u / step + 0.5));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var levels = Math.pow(2, v.n), step = 1000 * TOP / levels;
      return { levels: levels, step: step, error: step / 2, say: v.n <= 4 ? "rough" : v.n <= 7 ? "teeth" : "smooth" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], line = [], stairs = [], i, y, last = null;
      [0, 1, 2].forEach(function (u) {
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(Y(u)) + '" x2="' + X1 + '" y2="' + t.f2(Y(u)) + '"/>');
        out.push('<text class="num" text-anchor="end" x="' + (X0 - 6) + '" y="' + t.f2(Y(u) + 3.5) + '">' + u + "</text>");
      });
      for (i = 0; i <= 1200; i++) {
        if (i % 8 === 0) line.push(t.f2(X(i / 1200)) + "," + t.f2(Y(wave(i / 1200))));
        y = rounded(wave(i / 1200), v.n);
        if (last !== null && y !== last) stairs.push(t.f2(X(i / 1200)) + "," + t.f2(Y(last)));
        if (y !== last || i === 1200) stairs.push(t.f2(X(i / 1200)) + "," + t.f2(Y(y)));
        last = y;
      }
      out.push('<polyline points="' + line.join(" ") + '" style="fill:none;stroke-width:4;stroke-opacity:0.35;' + ink(GREY) + '"/>');
      out.push('<polyline points="' + stairs.join(" ") + '" style="fill:none;stroke-width:1.6;' + ink(BLUE) + '"/>');
      out.push('<text class="lab" x="10" y="16">' + (vi ? "điện áp, V" : "voltage, V") + "</text>");
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="' + (FOOT + 22) + '">' + (vi ? "thời gian" : "time") + "</text>");
      out.push('<text class="lab" text-anchor="end" x="' + X1 + '" y="16">' + v.n + " bit" + (vi ? "" : "s") + "</text>");
      return out.join("");
    }
  };
})());
