/* F2, chapter 5: rinsing a beaker. The bars are on a scale of tens: each line is ten times less salt than the one above it. */
chbFigure("rinse-again", (function () {
  var W = 440, H = 260, X0 = 208, X1 = 424, Y0 = 220, Y1 = 28, LOW = -7, HIGH = 1, WATER = "#A3BED5", LINE = "#3E78A8", MARK = "#B3472F";

  function left(v, k) { return 100 * v.r / 50 * Math.pow(v.r / (v.r + v.v), k); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = left(v, v.k);
      return { left: x, factor: (v.r + v.v) / v.r, water: v.k * v.v, say: v.k === 0 ? "none" : v.k * v.v > 50 ? "full" : x > 0.08 ? "more" : "fine" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x, h, shade;
      function Y(share) { return Y0 - (Y0 - Y1) * (Math.max(LOW, Math.log(share) / Math.LN10) - LOW) / (HIGH - LOW); }
      /* the beaker with the water of the last rinse and the film on its wall */
      h = v.k ? Math.max(4, v.v * 2.4) : 0;
      shade = Math.max(0.15, 1 - v.k * 0.3);
      if (h) out.push('<rect x="32" y="' + t.f2(196 - h) + '" width="106" height="' + t.f2(h) + '" fill="' + WATER + '" fill-opacity="' + t.f2(shade * 0.6) + '"/>');
      x = 1 + 3 * v.r;
      out.push('<path d="M' + t.f2(31 + x) + " 90V" + t.f2(197 - x) + "H" + t.f2(139 - x) + 'V90" fill="none" stroke="' + LINE + '" stroke-opacity="' + t.f2(shade) + '" stroke-width="' + t.f2(2 * x) + '"/>');
      out.push('<path d="M22 56L30 62V198H140V62L148 56" fill="none" stroke="#1a1a1a" stroke-width="2"/>');
      out.push('<text class="lab" x="85" y="' + (Y0 + 16) + '" text-anchor="middle">' + (vi ? "lớp nước dính: " : "film: ") + String(v.r).replace(".", vi ? "," : ".") + " mL</text>");
      out.push('<text class="lab" x="85" y="' + (Y0 + 33) + '" text-anchor="middle">' + v.k + " × " + v.v + " mL</text>");
      for (k = LOW; k <= HIGH; k += 2) {
        y = Y(Math.pow(10, k));
        out.push('<line class="grid" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>');
        out.push('<text class="num" x="' + (X0 - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + (k === 1 ? "10" : k < 0 ? "0" + (vi ? "," : ".") + new Array(-k).join("0") + "1" : "1") + "</text>");
      }
      for (k = 0; k <= 5; k++) {
        x = X0 + 8 + k * 35;
        y = Y(left(v, k));
        out.push('<rect x="' + x + '" y="' + t.f2(y) + '" width="24" height="' + t.f2(Y0 - y) + '" fill="' + (k === v.k ? MARK : WATER) + '" fill-opacity="' + (k > v.k ? 0.3 : 1) + '"/>');
        out.push('<text class="num" x="' + (x + 12) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      y = Y(0.08);
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="ref" x1="' + X0 + '" y1="' + t.f2(y) + '" x2="' + X1 + '" y2="' + t.f2(y) + '"/>');
      out.push('<text class="tick" x="' + X1 + '" y="' + t.f2(y - 5) + '" text-anchor="end">' + (vi ? "bình 100 mL: 0,08 %" : "the flask: 0.08 %") + "</text>");
      out.push('<text class="lab" x="' + (X0 - 40) + '" y="14">' + (vi ? "muối còn lại, %" : "salt left, %") + '</text><text class="lab" x="' + X1 + '" y="' + (Y0 + 34) + '" text-anchor="end">' + (vi ? "số lần tráng" : "rinses") + "</text>");
      return out.join("");
    },
  };
})());
