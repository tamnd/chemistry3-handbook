/* T6, chapter 11: the length of a bed and its loss of pressure for one task, against the width of the grains and the empty share. See figure.yaml. */
chbFigure("bds-size-on-a-slider", (function () {
  var W = 440, H = 290, L = 46, R = 262, TOP = 40, FOOT = 228, SKY = "#0E7490", CLAY = "#A8876A";
  function share(mm) { var p = mm * 1e-3 / 6 * Math.sqrt(1e9); return (1 / Math.tanh(3 * p) - 1 / (3 * p)) / p; }
  function bed(mm, e) { return 0.5 * Math.log(5) / (share(mm) * (1 - e)); }
  function steep(mm, e) { var d = mm * 1e-3; return 150 * (1 - e) * (1 - e) / (e * e * e) * 1.8e-5 * 0.5 / (d * d) + 1.75 * (1 - e) / (e * e * e) * 1.2 * 0.25 / d; }
  function loss(mm, e) { return bed(mm, e) * steep(mm, e) / 1000; }
  function px(mm) { return L + (R - L) * mm / 8; }
  function py(k) { return FOOT - (FOOT - TOP) * k / 300; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = v.gap / 100, k = loss(v.width, e), end = 1.75 * Math.log(5) * Math.sqrt(1e9) * 1.2 * 0.125 / (6 * e * e * e) / 1000;
      return { length: bed(v.width, e), loss: k, works: 100 * share(v.width), say: k > 2.5 * end ? "fine" : k > 1.3 * end ? "between" : "coarse" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], d = "", i, mm, k, e = v.gap / 100, tall = Math.min(2.3 * m.length, 196), w = Math.min(m.loss, 300);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 100, 200, 300].forEach(function (y) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(y)) + '" x2="' + R + '" y2="' + t.f2(py(y)) + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(y) + 4) + '" text-anchor="end">' + y + "</text>");
      });
      [0, 2, 4, 6, 8].forEach(function (x) { out.push('<text class="num" x="' + t.f2(px(x)) + '" y="' + (FOOT + 15) + '" text-anchor="middle">' + x + "</text>"); });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '"/>');
      for (i = 0; i <= 160; i++) {
        mm = 0.3 + 7.7 * (i / 160) * (i / 160);
        k = loss(mm, e);
        if (k <= 300) d += (d ? "L" : "M") + t.f2(px(mm)) + " " + t.f2(py(k));
      }
      out.push('<path fill="none" stroke="' + SKY + '" stroke-width="2.6" d="' + d + '"/>');
      if (m.loss <= 300) out.push('<circle class="dot" cx="' + t.f2(px(v.width)) + '" cy="' + t.f2(py(w)) + '" r="5"/>');
      else out.push('<text class="lab" x="' + t.f2(px(v.width) + 8) + '" y="' + (TOP + 14) + '" text-anchor="start">' + (vi ? "trên khung hình" : "above the picture") + "</text>");
      out.push('<text class="lab" x="6" y="18" text-anchor="start">' + (vi ? "áp suất mất đi, kPa" : "loss of pressure, kPa") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "bề rộng của hạt, mm" : "width of the grain, mm") + "</text>");
      out.push('<rect x="345" y="' + t.f2(FOOT - tall) + '" width="26" height="' + t.f2(tall) + '" fill="' + CLAY + '" fill-opacity="0.55" stroke="' + CLAY + '" stroke-width="1.6"/>');
      out.push('<path class="axis" d="M300 ' + FOOT + 'H420"/>');
      out.push('<text class="num" x="358" y="' + t.f2(FOOT - tall - 8) + '" text-anchor="middle">' + t.num(m.length, 1) + " m</text>");
      out.push('<text class="lab" x="358" y="' + (FOOT + 18) + '" text-anchor="middle">' + (vi ? "chiều cao của lớp hạt" : "height of the bed") + "</text>");
      return out.join("");
    },
  };
})());
