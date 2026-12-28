/* T3, chapter 8: what is left of a substance on the way down a river. See figure.yaml. */
chbFigure("dgr-river-after-five-days", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 358, Y0 = 220, Y1 = 34, DAYS = 5;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function left(t, half) { return 100 * Math.pow(0.5, t / half); }
  function sx(x) { return X0 + (X1 - X0) * x / DAYS; }
  function sy(y) { return Y0 - (Y0 - Y1) * y / 100; }
  function curve(half) {
    var d = "", k;
    for (k = 0; k <= 100; k++) d += (k ? "L" : "M") + sx(0.05 * k).toFixed(2) + " " + sy(left(0.05 * k, half)).toFixed(2);
    return d;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var now = v.half * Math.pow(2, (20 - v.temp) / 10), sea = left(DAYS, now);
      return { now: now, sea: sea, warm: left(DAYS, v.half), say: sea < 10 ? "little" : sea <= 75 ? "part" : "most" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = sy(m.sea), b = sy(m.warm);
      for (k = 0; k <= 100; k += 25) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k) + 4) + '" text-anchor="end">' + k + "</text>";
      }
      for (k = 0; k <= DAYS; k++) out += '<text class="num" x="' + t.f2(sx(k)) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      out += '<text class="lab" x="' + X0 + '" y="18" text-anchor="start">' + (vi ? "phần trăm còn lại" : "percent left") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="' + (Y0 + 38) + '" text-anchor="middle">' + (vi ? "số ngày trên đường ra biển" : "days on the way to the sea") + "</text>";
      if (v.temp !== 20) {
        if (Math.abs(a - b) < 16) b = a + (v.temp < 20 ? 16 : -16);
        if (b > Y0) { b = Y0; a = Y0 - 16; }
        if (b < Y1 - 8) { b = Y1 - 8; a = b + 16; }
        out += '<path class="path" d="' + curve(v.half) + '" style="stroke:' + ink("#6B7280") + ';stroke-dasharray:6 4"/>';
        out += '<text class="lab" x="' + (X1 + 8) + '" y="' + t.f2(b + 4) + '" text-anchor="start" style="fill:' + ink("#6B7280") + '">' + (vi ? "ở 20 °C" : "at 20 °C") + "</text>";
      }
      out += '<path class="path" d="' + curve(m.now) + '" style="stroke:' + ink("#6D28D9") + '"/>';
      out += '<text class="lab" x="' + (X1 + 8) + '" y="' + t.f2(a + 4) + '" text-anchor="start" style="fill:' + ink("#6D28D9") + '">' + (vi ? "ở " : "at ") + v.temp + " °C</text>";
      return out;
    }
  };
})());
