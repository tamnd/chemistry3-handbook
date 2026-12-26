/* F6, chapter 3: pounds that stay in the willow from the air and from the water. The sum has to be 164.2 pounds. */
chbFigure("willow-slider", (function () {
  var W = 440, H = 300, LEFT = 46, RIGHT = 418, TOP = 36, FOOT = 248, GAIN = 164.1875, LOW = 33, HIGH = 49;

  function px(u) { return LEFT + (RIGHT - LEFT) * u / 200; }
  function py(w) { return FOOT - (FOOT - TOP) * w / 200; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var sum = v.air + v.water, out = { sum: sum, miss: sum - GAIN, share: sum > 0 ? 100 * v.air / sum : 0 };
      out.say = out.miss < -1 ? "short" : out.miss > 1 ? "over" : v.air < LOW ? "few" : v.air > HIGH ? "many" : "closes";
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, x = px(v.air), y = py(v.water), end = v.air > 100;
      out.push('<rect class="fill-soft" x="' + t.f2(px(LOW)) + '" y="' + TOP + '" width="' + t.f2(px(HIGH) - px(LOW)) + '" height="' + (FOOT - TOP) + '"/>');
      for (i = 0; i <= 200; i += 50) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(i)) + '" x2="' + RIGHT + '" y2="' + t.f2(py(i)) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
        out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 17) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + LEFT + '" y2="' + TOP + '"/>');
      out.push('<text class="lab" x="8" y="20" text-anchor="start">' + (vi ? "pound ở lại từ nước" : "pounds that stay from the water") + "</text>");
      out.push('<text class="lab" x="' + ((LEFT + RIGHT) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "pound ở lại từ không khí" : "pounds that stay from the air") + "</text>");
      out.push('<line class="path" x1="' + t.f2(px(0)) + '" y1="' + t.f2(py(GAIN)) + '" x2="' + t.f2(px(GAIN)) + '" y2="' + t.f2(py(0)) + '"/>');
      out.push('<text class="lab" x="' + t.f2(px(HIGH) + 6) + '" y="' + (FOOT - 10) + '" text-anchor="start">' + (vi ? "đủ cho carbon" : "enough for the carbon") + "</text>");
      out.push('<line class="ref" x1="' + t.f2(x) + '" y1="' + FOOT + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '"/>');
      out.push('<line class="ref" x1="' + LEFT + '" y1="' + t.f2(y) + '" x2="' + t.f2(x) + '" y2="' + t.f2(y) + '"/>');
      out.push('<circle class="dot" r="6" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>');
      out.push('<text class="num" x="' + t.f2(x + (end ? -11 : 11)) + '" y="' + t.f2(y + (v.water > 185 ? 18 : -9)) + '" text-anchor="' + (end ? "end" : "start") + '">' + v.air + " + " + v.water + "</text>");
      return out.join("");
    },
  };
})());
