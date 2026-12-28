/* T2, chapter 1: ten walkers, a fair coin and up to a hundred throws. The coin is mulberry32 with one fixed start for each crowd. */
chbFigure("stw-coin-walk", (function () {
  var W = 440, H = 330, MID = 226, PX = 4.7, FOOT = 284, TOP = 40;

  function walks(crowd, n) {
    var s = (crowd * 7919 + 17) >>> 0, all = [], i, k, p, row, z;
    for (i = 0; i < 10; i++) {
      for (row = [0], p = 0, k = 0; k < 100; k++) {
        s = (s + 0x6D2B79F5) >>> 0;
        z = Math.imul(s ^ (s >>> 15), s | 1);
        z ^= z + Math.imul(z ^ (z >>> 7), z | 61);
        p += (((z ^ (z >>> 14)) >>> 0) < 2147483648) ? -1 : 1;
        row.push(p);
      }
      all.push(row.slice(0, n + 1));
    }
    return all;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var ends = walks(v.crowd, v.throws).map(function (w) { return w[w.length - 1]; }), sq = 0, sum = 0, out;
      ends.forEach(function (x) { sq += x * x; sum += x; });
      out = { typical: Math.sqrt(sq / 10), root: Math.sqrt(v.throws), middle: sum / 10 };
      out.say = v.throws === 0 ? "start" : Math.abs(out.typical / out.root - 1) <= 0.25 ? "near" : "apart";
      return out;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i;
      function px(p) { return MID + PX * p; }
      function py(k) { return FOOT - (FOOT - TOP) * k / 100; }
      out.push('<rect class="fill-soft" x="' + t.f2(px(-m.root)) + '" y="' + TOP + '" width="' + t.f2(2 * PX * m.root) + '" height="' + (FOOT - TOP) + '"/>');
      for (i = -40; i <= 40; i += 20) {
        out.push('<line class="grid" x1="' + t.f2(px(i)) + '" y1="' + TOP + '" x2="' + t.f2(px(i)) + '" y2="' + FOOT + '"/>');
        out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + (i < 0 ? "−" + -i : i) + "</text>");
      }
      for (i = 0; i <= 100; i += 50) {
        out.push('<text class="num" x="32" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i + "</text>");
      }
      out.push('<line class="axis" x1="38" y1="' + FOOT + '" x2="414" y2="' + FOOT + '"/>');
      out.push('<line class="axis" x1="38" y1="' + FOOT + '" x2="38" y2="' + TOP + '"/>');
      out.push('<text class="lab" x="8" y="20" text-anchor="start">' + (vi ? "lần tung" : "throws") + "</text>");
      out.push('<text class="lab" x="226" y="' + (FOOT + 36) + '" text-anchor="middle">' + (vi ? "vị trí, tính bằng bước" : "place in steps") + "</text>");
      out.push('<text class="lab" x="414" y="20" text-anchor="end">' + (vi ? "dải: căn bậc hai của số lần tung" : "band: the root of the throws") + "</text>");
      walks(v.crowd, v.throws).forEach(function (w) {
        var d = w.map(function (p, k) { return (k ? "L" : "M") + t.f2(px(p)) + " " + t.f2(py(k)); }).join(" ");
        out.push('<path class="path" fill="none" d="' + d + '" stroke-opacity="0.55"/>');
        out.push('<circle class="dot" r="4" cx="' + t.f2(px(w[w.length - 1])) + '" cy="' + t.f2(py(w.length - 1)) + '"/>');
      });
      return out.join("");
    },
  };
})());
