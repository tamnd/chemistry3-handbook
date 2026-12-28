/* T3, chapter 2: the air of a room of 50 m3 with a leak, during a shift of eight hours that begins with clean air.
   c(t) = G / (n V) (1 - exp(-n t)), with the limit 25 mg/m3. */
chbFigure("hzx-room-fills", (function () {
  var W = 440, H = 280, L = 48, R = 424, TOP = 40, FOOT = 226, END = 8, V = 50, LIMIT = 25;

  function steady(v) { return 1000 * v.leak / (v.change * V); }
  function air(v, h) { return steady(v) * (1 - Math.exp(-v.change * h)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = steady(v), q = c / LIMIT;
      return { steady: c, quotient: q, ninety: Math.log(10) / v.change, end: air(v, END), say: q > 1 ? "over" : q > 0.5 ? "near" : "below" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", most = Math.max(30, air(v, END)), step = most > 100 ? 50 : most > 40 ? 20 : 10, high = Math.ceil(most / step) * step,
        out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, d = "", x, y;
      function px(h) { return L + (R - L) * h / END; }
      function py(c) { return FOOT - (FOOT - TOP) * c / high; }
      for (i = 0; i <= 160; i++) { d += (i ? "L" : "M") + t.f2(px(i / 20)) + " " + t.f2(py(air(v, i / 20))); }
      out.push('<path class="fill-soft" d="' + d + "L" + R + " " + FOOT + "L" + L + " " + FOOT + 'Z"/>');
      for (i = 0; i <= high; i += step) {
        y = t.f2(py(i));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      for (i = 0; i <= END; i++) {
        out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + R + '" y2="' + FOOT + '"/>');
      out.push('<path class="path" d="' + d + '"/>');
      y = t.f2(py(LIMIT));
      out.push('<line class="ref" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
      x = px(Math.min(END, m.ninety));
      out.push('<circle class="dot-a" cx="' + t.f2(x) + '" cy="' + t.f2(py(air(v, Math.min(END, m.ninety)))) + '" r="4"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "mg trong một mét khối (nét đứt: giới hạn 25; chấm: 90 %)" : "mg in a cubic metre (broken line: the limit, 25; dot: 90 %)") + "</text>");
      out.push('<text class="lab" x="' + t.f2((L + R) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "giờ từ đầu ca" : "hours since the start of the shift") + "</text>");
      return out.join("");
    },
  };
})());
