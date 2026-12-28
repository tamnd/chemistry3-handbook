/* M3, chapter 14: kilograms of carbon dioxide for one year of a phone, for one to ten years of use. */
chbFigure("year-by-year", (function () {
  var W = 440, H = 290, L = 40, R = 424, TOP = 34, FOOT = 240, HIGH = 80, ONCE = 51, STEEL = "#475569", GREEN = "#0F766E", WIDE = (R - L) / 10;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function py(e) { return FOOT - (FOOT - TOP) * e / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var making = ONCE / v.years;
      return { year: making + v.use, making: making, next: making - ONCE / (v.years + 1), say: making >= v.use ? "making" : "use" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, now;
      function bar(from, high, hex, full) {
        return '<rect x="' + t.f2(x + 5) + '" y="' + t.f2(py(from + high)) + '" width="' + t.f2(WIDE - 10) + '" height="' + t.f2(py(from) - py(from + high)) + '" style="' + ink("fill", hex) + ";fill-opacity:" + (full ? 0.95 : 0.3) + '"/>';
      }
      for (k = 0; k <= 4; k++) {
        y = py(20 * k);
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(y) + '" x2="' + R + '" y2="' + t.f2(y) + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + 20 * k + "</text>");
      }
      for (k = 1; k <= 10; k++) {
        x = L + WIDE * (k - 1);
        now = k === v.years;
        out.push(bar(0, v.use, GREEN, now) + bar(v.use, ONCE / k, STEEL, now));
        out.push('<text class="num" x="' + t.f2(x + WIDE / 2) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      x = L + WIDE * (v.years - 0.5);
      out.push('<circle class="dot-a" r="5" cx="' + t.f2(x) + '" cy="' + t.f2(py(m.year)) + '"/>');
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "kg carbon dioxide cho một năm" : "kg of carbon dioxide for one year") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "số năm sử dụng" : "years of use") + "</text>");
      out.push('<text class="lab" x="416" y="56" text-anchor="end" style="' + ink("fill", STEEL) + '">' + (vi ? "xám: làm ra và vận chuyển" : "grey: making and transport") + "</text>");
      out.push('<text class="lab" x="416" y="74" text-anchor="end" style="' + ink("fill", GREEN) + '">' + (vi ? "xanh: sử dụng" : "green: use") + "</text>");
      return out.join("");
    },
  };
})());
