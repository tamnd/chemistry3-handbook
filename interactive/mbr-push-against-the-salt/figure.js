/* T2, chapter 12: the water through a dense skin against the pressure on the sea water. J = A (p - P), P = 26 bar at 35 g/L and in proportion to the salt. */
chbFigure("mbr-push-against-the-salt", (function () {
  var W = 440, H = 240, X = 52, BAR = 3.5, ZERO = 142, FLOW = 1.1, A = 1.0;

  function px(p) { return X + BAR * p; }
  function py(j) { return ZERO - FLOW * j; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var pi = 26 * v.salt / 35, flow = A * (v.pressure - pi);
      return {
        pi: pi, flow: flow, work: pi / 36,
        say: Math.abs(flow) < 0.5 ? "rest" : flow < 0 ? "back" : flow < pi ? "slow" : "fast",
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y;
      for (k = 0; k <= 100; k += 20) {
        out.push('<line class="grid" x1="' + px(k) + '" y1="' + py(100) + '" x2="' + px(k) + '" y2="' + py(-40) + '"/>');
        out.push('<text class="num" x="' + px(k) + '" y="' + (py(-40) + 14) + '" text-anchor="middle">' + k + "</text>");
      }
      for (k = -40; k <= 80; k += 40) {
        out.push('<line class="grid" x1="' + px(0) + '" y1="' + t.f2(py(k)) + '" x2="' + px(100) + '" y2="' + t.f2(py(k)) + '"/>');
        out.push('<text class="num" x="' + (px(0) - 6) + '" y="' + t.f2(py(k) + 3.5) + '" text-anchor="end">' + String(k).replace("-", "−") + "</text>");
      }
      out.push('<path class="fill-soft" d="M' + t.f2(px(m.pi)) + " " + ZERO + "L" + px(100) + " " + t.f2(py(100 - m.pi)) + "L" + px(100) + " " + ZERO + 'Z"/>');
      out.push('<line class="axis" x1="' + px(0) + '" y1="' + ZERO + '" x2="' + px(100) + '" y2="' + ZERO + '"/>');
      out.push('<line class="axis" x1="' + px(0) + '" y1="' + py(100) + '" x2="' + px(0) + '" y2="' + py(-40) + '"/>');
      out.push('<path class="path" d="M' + px(0) + " " + t.f2(py(-m.pi)) + "L" + px(100) + " " + t.f2(py(100 - m.pi)) + '"/>');
      y = py(m.flow);
      out.push('<line class="ref" x1="' + t.f2(px(v.pressure)) + '" y1="' + ZERO + '" x2="' + t.f2(px(v.pressure)) + '" y2="' + t.f2(y) + '"/>');
      out.push('<circle class="dot" r="4.5" cx="' + t.f2(px(v.pressure)) + '" cy="' + t.f2(y) + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "nước, L/(m² h)" : "water, L/(m² h)") + "</text>");
      out.push('<text class="lab" x="' + px(50) + '" y="' + (py(-40) + 32) + '" text-anchor="middle">' + (vi ? "áp suất, bar" : "pressure, bar") + "</text>");
      out.push('<text class="lab" x="' + px(8) + '" y="' + py(66) + '" text-anchor="start">' + (vi ? "nước ngọt chảy ra" : "fresh water comes out") + "</text>");
      out.push('<text class="lab" x="' + (px(100) - 6) + '" y="' + py(-28) + '" text-anchor="end">' + (vi ? "nước chảy vào nước biển" : "water runs into the sea water") + "</text>");
      return out.join("");
    },
  };
})());
