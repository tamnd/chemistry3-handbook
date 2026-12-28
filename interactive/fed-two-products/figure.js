/* T4, chapter 2: what one tonne of A must bring against the price of B (left), and who pays the 131 of one run (right). */
chbFigure("fed-two-products", (function () {
  var W = 440, H = 240, COST = 131, LEFT = 36, WIDE = 210, TOP = 34, FOOT = 190;

  function px(b) { return LEFT + WIDE * (b + 40) / 140; }
  function py(a) { return FOOT - (FOOT - TOP) * a / 200; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = v.much * v.price;
      return { a: COST - b, b: b, say: v.price > 0 ? "pays" : v.price < 0 ? "waste" : "gift" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x0 = 304, x1 = 364, line = py(COST);
      [0, 50, 100, 150, 200].forEach(function (a) {
        out.push('<line class="grid" x1="' + LEFT + '" y1="' + py(a) + '" x2="' + (LEFT + WIDE) + '" y2="' + py(a) + '"/>');
        out.push('<text class="num" x="' + (LEFT - 6) + '" y="' + (py(a) + 3.5) + '" text-anchor="end">' + a + "</text>");
      });
      [-40, 0, 40, 80].forEach(function (b) {
        out.push('<text class="num" x="' + px(b) + '" y="' + (FOOT + 14) + '" text-anchor="middle">' + String(b).replace("-", "\u2212") + "</text>");
      });
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + TOP + '" x2="' + LEFT + '" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + (LEFT + WIDE) + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "một tấn A phải bán được" : "what one tonne of A must bring") + "</text>");
      out.push('<text class="lab" x="' + (LEFT + WIDE / 2) + '" y="' + (FOOT + 34) + '" text-anchor="middle">' + (vi ? "giá một tấn B" : "price of one tonne of B") + "</text>");
      out.push('<path class="path" d="M' + px(-40) + " " + t.f2(py(COST + 40 * v.much)) + "L" + px(100) + " " + t.f2(py(COST - 100 * v.much)) + '"/>');
      out.push('<circle class="dot-a" r="4.5" cx="' + t.f2(px(v.price)) + '" cy="' + t.f2(py(m.a)) + '"/>');
      out.push('<text class="lab" x="' + t.f2(px(v.price) + (v.price > 60 ? 0 : 8)) + '" y="' + t.f2(py(m.a) - (v.price > 60 ? 14 : 9)) + '" text-anchor="' + (v.price > 60 ? "middle" : "start") + '">' + m.a.toFixed(0) + "</text>");
      out.push('<rect class="fill-soft" x="' + x0 + '" y="' + t.f2(py(m.a)) + '" width="' + (x1 - x0) + '" height="' + t.f2(FOOT - py(m.a)) + '"/>');
      out.push('<rect class="line" x="' + x0 + '" y="' + t.f2(py(m.a)) + '" width="' + (x1 - x0) + '" height="' + t.f2(FOOT - py(m.a)) + '"/>');
      if (m.b > 0) out.push('<rect class="fill-a" x="' + x0 + '" y="' + t.f2(line) + '" width="' + (x1 - x0) + '" height="' + t.f2(py(m.a) - line) + '"/>');
      out.push('<line class="ref" x1="284" y1="' + t.f2(line) + '" x2="384" y2="' + t.f2(line) + '"/>');
      out.push('<text class="lab" x="388" y="' + t.f2(line + 4) + '" text-anchor="start">131</text>');
      out.push('<text class="lab" x="' + (x1 + 8) + '" y="' + t.f2(Math.min((py(m.a) + FOOT) / 2 + 4, FOOT - 1)) + '" text-anchor="start">A ' + m.a.toFixed(0) + "</text>");
      if (m.b > 0) out.push('<text class="lab" x="' + (x0 - 6) + '" y="' + t.f2((line + py(m.a)) / 2 + 4) + '" text-anchor="end">B ' + m.b.toFixed(0) + "</text>");
      out.push('<line class="axis" x1="284" y1="' + FOOT + '" x2="384" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="334" y="18" text-anchor="middle">' + (vi ? "ai trả chi phí 131 của mẻ" : "who pays the 131 of one run") + "</text>");
      return out.join("");
    },
  };
})());
