/* T3, chapter 1: a store that gets 1000 t in each year up to the last filling and loses the same share of its content in each year.
   S(n+1) = (1 - k) S(n) + a, over 100 years. */
chbFigure("www-a-store-with-a-hole", (function () {
  var W = 440, H = 280, L = 52, R = 424, TOP = 40, FOOT = 226, END = 100, A = 1000;

  function run(leak, last) {
    var k = leak / 100, s = 0, all = [0], n;
    for (n = 1; n <= END; n++) { s = (1 - k) * s + (n <= last ? A : 0); all.push(s); }
    return all;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = v.leak / 100, all = run(v.leak, v.last), top = all[v.last], left = all[END];
      return {
        store: top, out: k * top, half: Math.log(0.5) / Math.log(1 - k), left: 100 * left / top,
        say: v.last * k > 3 ? "level" : left > 0.5 * top ? "slow" : "after"
      };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", all = run(v.leak, v.last), most = Math.max(10000, all[v.last]), step = most > 40000 ? 20000 : most > 20000 ? 10000 : 5000,
        high = Math.ceil(most / step) * step, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, d = "", x, y;
      function px(n) { return L + (R - L) * n / END; }
      function py(s) { return FOOT - (FOOT - TOP) * s / high; }
      for (i = 0; i <= END; i++) { d += (i ? "L" : "M") + t.f2(px(i)) + " " + t.f2(py(all[i])); }
      out.push('<path class="fill-soft" d="' + d + "L" + R + " " + FOOT + "L" + L + " " + FOOT + 'Z"/>');
      for (i = 0; i <= high; i += step) {
        y = t.f2(py(i));
        out.push('<line class="grid" x1="' + L + '" y1="' + y + '" x2="' + R + '" y2="' + y + '"/>');
        out.push('<text class="num" x="' + (L - 6) + '" y="' + t.f2(py(i) + 4) + '" text-anchor="end">' + i / 1000 + "</text>");
      }
      for (i = 0; i <= END; i += 20) {
        out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="axis" x1="' + L + '" y1="' + FOOT + '" x2="' + R + '" y2="' + FOOT + '"/>');
      out.push('<path class="path" d="' + d + '"/>');
      x = t.f2(px(v.last));
      out.push('<line class="ref" x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="8" y="18" text-anchor="start">' + (vi ? "nghìn tấn trong kho (nét đứt: năm đổ cuối cùng)" : "thousand tonnes in the store (broken line: the last filling)") + "</text>");
      out.push('<text class="lab" x="' + t.f2((L + R) / 2) + '" y="' + (FOOT + 38) + '" text-anchor="middle">' + (vi ? "năm" : "years") + "</text>");
      return out.join("");
    },
  };
})());
