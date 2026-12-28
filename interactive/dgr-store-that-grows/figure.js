/* T3, chapter 8: the store for one kilogram a day, with a day when the input stops. See figure.yaml. */
chbFigure("dgr-store-that-grows", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 358, Y0 = 220, Y1 = 34, DAYS = 730, TOP = 450;
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function store(half, stop, t) {
    var end = half / Math.LN2, s = end * (1 - Math.pow(0.5, Math.min(t, stop) / half));
    return t > stop ? s * Math.pow(0.5, (t - stop) / half) : s;
  }
  function sx(x) { return X0 + (X1 - X0) * x / DAYS; }
  function sy(y) { return Y0 - (Y0 - Y1) * y / TOP; }
  function curve(half, stop, from, to) {
    var d = "", k, x;
    for (k = 0; k <= 80; k++) { x = from + (to - from) * k / 80; d += (k ? "L" : "M") + sx(x).toFixed(2) + " " + sy(store(half, stop, x)).toFixed(2); }
    return d;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = store(v.half, v.stop, v.stop), last = store(v.half, v.stop, DAYS);
      return { top: top, last: last, end: v.half / Math.LN2, say: v.stop === DAYS ? "on" : last < 0.01 * top ? "gone" : last < 0.5 * top ? "some" : "long" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', a = sy(m.last), b = sy(store(v.half, DAYS, DAYS)), x = sx(v.stop), grey = ink("#6B7280");
      for (k = 0; k <= 400; k += 100) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k) + 4) + '" text-anchor="end">' + k + "</text>";
      }
      for (k = 0; k <= 700; k += 100) out += '<text class="num" x="' + t.f2(sx(k)) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '"/>';
      out += '<text class="lab" x="' + X0 + '" y="18" text-anchor="start">' + (vi ? "lượng tồn, kg" : "store in kg") + "</text>";
      out += '<text class="lab" x="' + ((X0 + X1) / 2) + '" y="' + (Y0 + 38) + '" text-anchor="middle">' + (vi ? "ngày" : "day") + "</text>";
      if (v.stop < DAYS) {
        if (a - b < 16) b = a - 16;
        out += '<line x1="' + t.f2(x) + '" y1="40" x2="' + t.f2(x) + '" y2="' + Y0 + '" style="stroke:' + grey + ';stroke-width:1.2;stroke-dasharray:2 3"/>';
        out += '<text class="lab" x="' + t.f2(Math.min(Math.max(x, 100), 310)) + '" y="34" text-anchor="middle">' + (vi ? "ngừng thải" : "the input stops") + "</text>";
        out += '<path class="path" d="' + curve(v.half, DAYS, v.stop, DAYS) + '" style="stroke:' + grey + ';stroke-dasharray:6 4"/>';
        out += '<text class="lab" x="' + (X1 + 8) + '" y="' + t.f2(b + 4) + '" text-anchor="start" style="fill:' + grey + '">' + (vi ? "nếu không ngừng" : "with no stop") + "</text>";
      }
      out += '<path class="path" d="' + curve(v.half, v.stop, 0, v.stop) + '" style="stroke:' + ink("#BE123C") + '"/>';
      if (v.stop < DAYS) out += '<path class="path" d="' + curve(v.half, v.stop, v.stop, DAYS) + '" style="stroke:' + ink("#BE123C") + '"/>';
      out += '<text class="lab" x="' + (X1 + 8) + '" y="' + t.f2(a + 4) + '" text-anchor="start" style="fill:' + ink("#BE123C") + '">' + t.num(m.last, 1) + " kg</text>";
      return out;
    }
  };
})());
