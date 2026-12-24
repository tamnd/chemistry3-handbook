/* A1, chapter 10: equal slices of a coloured liquid, the light that is left and the absorbance; see figure.yaml. */
chbFigure("slices-slider", (function () {
  var W = 400, H = 190, X0 = 46, STEP = 33, BASE = 172, HIGH = 62, MID = 48;

  function left(v, k) { return Math.pow(v.share / 100, k); }
  function dark(v, k) { return k ? -k * Math.log(v.share / 100) / Math.LN10 : 0; }
  function round(x, d) { var p = Math.pow(10, d); return Math.round(x * p) / p; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var light = 100 * left(v, v.slices);
      return { light: round(light, 1), absorbance: round(dark(v, v.slices), 3), say: v.slices === 0 ? "none" : light < 1 ? "little" : "some" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", top = Math.max(1, dark(v, 10)), k, h, x;
      out.push('<text class="num" x="4" y="11">' + (vi ? "chùm ánh sáng" : "the beam") + "</text>");
      for (k = 0; k <= v.slices; k++) {
        h = 56 * left(v, k); x = k ? X0 + STEP * (k - 1) : 4;
        out.push('<rect x="' + t.f2(x) + '" y="' + t.f2(MID - h / 2) + '" width="' + t.f2(k === v.slices ? W - 4 - x : k ? STEP : X0 - 4) + '" height="' + t.f2(h) + '" fill="#F2B705" fill-opacity="0.45"/>');
      }
      for (k = 1; k <= v.slices; k++) out.push('<rect x="' + (X0 + STEP * (k - 1) - 4) + '" y="17" width="8" height="62" fill="#A65A1E" fill-opacity="' + t.f2(1 - 0.85 * v.share / 100) + '" stroke="#5B6472" stroke-width="0.8"/>');
      out.push('<text class="num" x="4" y="98">' + (vi ? "độ hấp thụ, sau mỗi lát" : "absorbance, after each slice") + "</text>");
      for (k = 1; k <= v.slices; k++) {
        h = HIGH * dark(v, k) / top;
        out.push('<rect class="fill-a" x="' + (X0 + STEP * (k - 1) - 4) + '" y="' + t.f2(BASE - h) + '" width="' + (STEP - 3) + '" height="' + t.f2(h) + '"/>');
      }
      out.push('<line class="axis" x1="4" y1="' + BASE + '" x2="' + (W - 4) + '" y2="' + BASE + '"/>');
      for (k = 1; k <= v.slices; k++) out.push('<text class="num" x="' + (X0 + STEP * (k - 1) + 11) + '" y="' + (BASE + 13) + '" text-anchor="middle">' + k + "</text>");
      return out.join("");
    },
  };
})());
