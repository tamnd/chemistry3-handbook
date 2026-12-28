/* T2, chapter 7: the curve of two hot streams and the curve of two cold streams. The cold curve slides until the smallest step is reached. */
chbFigure("hxr-slide-to-the-pinch", (function () {
  var W = 440, H = 246, LEFT = 32, KW = 0.58, HOT = [[0, 30], [45, 60], [450, 150], [540, 180]], COLD = [[0, 20], [120, 80], [450, 135], [470, 140]];

  function px(q) { return LEFT + KW * q; }
  function py(temp) { return 32 + 0.95 * (190 - temp); }
  /* The heat at which the curve has this temperature. */
  function heat(curve, temp) {
    for (var k = 1; k < curve.length - 1 && curve[k][1] < temp; k++) { /* look for the piece */ }
    return curve[k - 1][0] + (temp - curve[k - 1][1]) * (curve[k][0] - curve[k - 1][0]) / (curve[k][1] - curve[k - 1][1]);
  }
  function temp(curve, q) {
    for (var k = 1; k < curve.length - 1 && curve[k][0] < q; k++) { /* look for the piece */ }
    return curve[k - 1][1] + (q - curve[k - 1][0]) * (curve[k][1] - curve[k - 1][1]) / (curve[k][0] - curve[k - 1][0]);
  }
  function clean(x, vi) { return vi ? x.replace(".", ",") : x; }
  function path(curve, by, t) {
    return curve.map(function (p, k) { return (k ? "L" : "M") + t.f2(px(p[0] + by)) + " " + t.f2(py(p[1])); }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      /* The two curves come closest where the second cold stream begins, at 80 °C. */
      var cooling = Math.max(70, heat(HOT, 80 + v.step) - 120), heating = cooling - 70;
      return {
        heating: heating, cooling: cooling, passed: 470 - heating, closest: temp(HOT, 120 + cooling) - 80,
        say: heating === 0 ? "free" : heating < 100 ? "limit" : "wide",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], q = 120 + m.cooling, k;
      out.push('<rect class="fill-soft" x="' + LEFT + '" y="24" width="' + t.f2(KW * m.cooling) + '" height="188"/>');
      if (m.heating > 0) {
        out.push('<rect class="fill-soft" x="' + t.f2(px(540)) + '" y="24" width="' + t.f2(KW * m.heating) + '" height="188"/>');
      }
      for (k = 50; k <= 150; k += 50) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + t.f2(py(k)) + '" x2="430" y2="' + t.f2(py(k)) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 5) + '" y="' + t.f2(py(k) + 3.5) + '" text-anchor="end">' + k + "</text>");
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="24" x2="' + LEFT + '" y2="212"/><line class="axis" x1="' + LEFT + '" y1="212" x2="430" y2="212"/>');
      for (k = 0; k <= 600; k += 200) {
        out.push('<text class="num" x="' + px(k) + '" y="224" text-anchor="middle">' + k + "</text>");
      }
      out.push('<text class="lab" x="231" y="239" text-anchor="middle">' + (vi ? "nhiệt, tính bằng kW" : "heat in kW") + "</text>");
      out.push('<text class="num" x="' + (LEFT - 5) + '" y="30" text-anchor="end">°C</text>');
      out.push('<path class="path" d="' + path(HOT, 0, t) + '"/><path class="line" d="' + path(COLD, m.cooling, t) + '"/>');
      out.push('<line class="ref" x1="' + t.f2(px(q)) + '" y1="' + t.f2(py(80 + m.closest)) + '" x2="' + t.f2(px(q)) + '" y2="' + t.f2(py(80)) + '"/>');
      out.push('<circle class="dot-a" r="3.5" cx="' + t.f2(px(q)) + '" cy="' + t.f2(py(80 + m.closest)) + '"/>');
      out.push('<circle class="dot" r="3.5" cx="' + t.f2(px(q)) + '" cy="' + t.f2(py(80)) + '"/>');
      out.push('<text class="lab" x="' + t.f2(px(q) + 6) + '" y="' + t.f2(py(58)) + '" text-anchor="start">' + clean(m.closest.toFixed(1), vi) + " K</text>");
      out.push('<text class="lab" x="' + t.f2(px(320)) + '" y="' + t.f2(py(148)) + '" text-anchor="end">' + (vi ? "các dòng nóng" : "hot streams") + "</text>");
      out.push('<text class="lab" x="' + t.f2(px(m.cooling + 465)) + '" y="' + t.f2(py(92)) + '" text-anchor="end">' + (vi ? "các dòng lạnh" : "cold streams") + "</text>");
      out.push('<text class="lab" x="' + LEFT + '" y="16" text-anchor="start">' + (vi ? "làm mát " : "cool ") + clean(m.cooling.toFixed(1), vi) + " kW</text>");
      out.push('<text class="lab" x="430" y="16" text-anchor="end">' + (vi ? "đun nóng " : "heat ") + clean(m.heating.toFixed(1), vi) + " kW</text>");
      return out.join("");
    },
  };
})());
