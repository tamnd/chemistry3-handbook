/* M3, chapter 14: where the first metal is after each round. Left in the circle, not collected, gone off in the melt. */
chbFigure("round-and-round", (function () {
  var W = 440, H = 290, L = 44, R = 424, TOP = 74, FOOT = 240, BLUE = "#1D4ED8", RED = "#BE123C", GOLD = "#B45309", WIDE = (R - L) / 11;

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function py(p) { return FOOT - (FOOT - TOP) * p / 100; }
  function after(k, v) {
    var q = v.collected * (1 - v.loss), sum = (1 - Math.pow(q, k)) / (1 - q);
    return { left: 100 * Math.pow(q, k), drawer: 100 * (1 - v.collected) * sum, melt: 100 * v.collected * v.loss * sum };
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = after(v.step, v), uses = 1 / (1 - v.collected * (1 - v.loss));
      return { left: a.left, drawer: a.drawer, melt: a.melt, uses: uses, say: uses >= 5 ? "many" : uses >= 2 ? "some" : "few" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, a;
      function bar(from, high, hex, part) {
        return '<rect x="' + t.f2(x + 4) + '" y="' + t.f2(py(from + high)) + '" width="' + t.f2(WIDE - 8) + '" height="' + t.f2(py(from) - py(from + high)) + '" style="' + ink("fill", hex) + ";fill-opacity:" + part + '"/>';
      }
      for (k = 0; k <= 2; k++) {
        y = py(50 * k);
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(y) + '" x2="' + R + '" y2="' + t.f2(y) + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(y + 4) + '" text-anchor="end">' + 50 * k + "</text>");
      }
      for (k = 0; k <= 10; k++) {
        x = L + WIDE * k;
        if (k <= v.step) {
          a = after(k, v);
          out.push(bar(0, a.left, BLUE, k === v.step ? 0.95 : 0.5) + bar(a.left, a.melt, GOLD, k === v.step ? 0.95 : 0.5) + bar(a.left + a.melt, a.drawer, RED, k === v.step ? 0.7 : 0.3));
        }
        out.push('<text class="num" x="' + t.f2(x + WIDE / 2) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + k + "</text>");
      }
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 40) + '" text-anchor="middle">' + (vi ? "số vòng qua lò nấu" : "rounds through the melt") + "</text>");
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "kim loại ban đầu, phần trăm" : "the first metal, in percent") + "</text>");
      out.push('<text class="lab" x="8" y="38" text-anchor="start" style="' + ink("fill", BLUE) + '">' + (vi ? "xanh: còn trong vòng" : "blue: still in the circle") + "</text>");
      out.push('<text class="lab" x="8" y="58" text-anchor="start" style="' + ink("fill", GOLD) + '">' + (vi ? "vàng: hao trong lò" : "gold: gone off in the melt") + "</text>");
      out.push('<text class="lab" x="432" y="38" text-anchor="end" style="' + ink("fill", RED) + '">' + (vi ? "đỏ: không thu gom" : "red: not collected") + "</text>");
      return out.join("");
    },
  };
})());
