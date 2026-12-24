/* F5, chapter 12: the number of water with two neighbours swapped, and with one digit typed wrong. The digits count from the left; the
   place in the sum counts from the right. The still twin is figs/F5/f5-12-digits.py. */
chbFigure("swap-two-digits", (function () {
  var W = 440, H = 236, WATER = [7, 7, 3, 2, 1, 8, 5];
  function sum(d) { return d.slice(0, 6).reduce(function (s, x, i) { return s + (6 - i) * x; }, 0); }
  function swapped(k) { var d = WATER.slice(), x = d[k - 1]; d[k - 1] = d[k]; d[k] = x; return d; }
  function typed(k, x) { var d = WATER.slice(); d[k - 1] = x; return d; }
  function same(d) { return d.join("") === WATER.join(""); }
  function agrees(d) { return sum(d) % 10 === d[6]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = typed(v.digit, v.value);
      return { swapsum: sum(swapped(v.pair)), typesum: sum(d), say: same(d) ? "same" : agrees(d) ? "silent" : "rings" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function put(k, d, marks, title) {
        var y = 26 + 76 * k, x = 8, good = agrees(d), old = same(d);
        out.push('<text class="lab" x="8" y="' + (y - 8) + '">' + title + "</text>");
        d.forEach(function (n, i) {
          if (i === 4 || i === 6) { out.push('<text class="lab" x="' + (x + 7) + '" y="' + (y + 22) + '" text-anchor="middle">-</text>'); x += 14; }
          var on = marks.indexOf(i + 1) >= 0;
          out.push('<rect x="' + x + '" y="' + y + '" width="25" height="32" stroke="currentColor" stroke-width="1" fill="#1D4ED8" fill-opacity="' + (on ? 0.24 : 0.03) +
            '"/><text x="' + (x + 12.5) + '" y="' + (y + 22) + '" font-size="17" font-family="monospace" text-anchor="middle" fill="currentColor">' + n + "</text>");
          x += 25;
        });
        out.push('<text class="lab" x="222" y="' + (y + 21) + '">' + (vi ? "tổng " : "the sum is ") + sum(d) + "</text>");
        var hue = !good ? "#BE123C" : old ? "#0F6868" : "#B45309", a = 318, b = y + 16;
        out.push('<path fill="none" stroke-width="2.6" style="stroke:color-mix(in srgb, ' + hue + ' 76%, var(--ink, #1a1a1a))" d="' +
          (good ? "M" + (a - 6) + " " + b + "l5 6 8 -13" : "M" + (a - 6) + " " + (b - 6) + "l12 12M" + (a + 6) + " " + (b - 6) + "l-12 12") + '"/>');
        var need = sum(d) % 10, words = !good ? (vi ? ["cần số " + need + ",", "mà lại là số " + d[6]] : ["needs a " + need + ",", "has a " + d[6]]) :
          old ? (vi ? ["khớp"] : ["it agrees"]) : (vi ? ["khớp,", "mà vẫn sai"] : ["it agrees,", "and it is wrong"]);
        words.forEach(function (w, i) { out.push('<text class="lab" x="332" y="' + (y + 21 + 17 * i - 8.5 * (words.length - 1)) + '">' + w + "</text>"); });
      }
      put(0, WATER, [], vi ? "số của nước" : "as it is");
      var p = swapped(v.pair);
      put(1, p, [v.pair, v.pair + 1], same(p) ? (vi ? "hai chữ số giống nhau: không đổi gì" : "two equal digits: nothing changes") : WATER[v.pair - 1] + (vi ? " và " : " and ") + WATER[v.pair] + (vi ? " đổi chỗ" : " changed places"));
      var q = typed(v.digit, v.value);
      put(2, q, [v.digit], same(q) ? (vi ? "gõ đúng" : "typed right") : vi ? "gõ " + v.value + " thay cho " + WATER[v.digit - 1] : "a " + v.value + " in place of the " + WATER[v.digit - 1]);
      return out.join("");
    },
  };
})());
