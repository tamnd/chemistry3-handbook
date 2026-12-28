/* B3, chapter 7: a gene with five exons, invented for this page. The three in the middle may stay or go. The still twin is figs/B3/b3-07-keep-or-leave.py. */
chbFigure("keep-or-leave", (function () {
  var W = 440, H = 200, LONG = [120, 60, 75, 61, 150], INK = ["#0F6868", "#1D4ED8", "#B45309", "#86198F", "#475569"], ONE = 0.62;
  function stay(v) { return [1, v.two, v.three, v.four, 1]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = stay(v), n = 0;
      LONG.forEach(function (a, k) { n += s[k] * a; });
      var gone = 3 - v.two - v.three - v.four;
      return { letters: n, rest: (466 - n) % 3, number: 1 + (1 - v.two) + 2 * (1 - v.three) + 4 * (1 - v.four), say: gone === 0 ? "all" : v.four === 0 ? "shift" : gone === 1 ? "one" : "none" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", s = stay(v), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', x = 14, top = [], u, gap = 30;
      function box(a, y, k, pale) {
        var w = LONG[k] * ONE;
        return '<rect x="' + f2(a) + '" y="' + y + '" width="' + f2(w) + '" height="26" rx="3" fill="' + INK[k] + '" fill-opacity="' + (pale ? 0.25 : 1) + '" stroke="' + INK[k] + '"' + (pale ? ' stroke-dasharray="4 3"' : "") +
          '/><text x="' + f2(a + w / 2) + '" y="' + (y + 18) + '" text-anchor="middle" font-size="13"' + (pale ? ' class="lab"' : ' fill="#FFFFFF"') + ">" + (k + 1) + "</text>";
      }
      LONG.forEach(function (a, k) { top.push(x); x += a * ONE + gap; });
      out += '<line class="axis" x1="14" y1="67" x2="' + f2(top[4]) + '" y2="67"/>';
      LONG.forEach(function (a, k) { out += '<rect class="bg" x="' + f2(top[k]) + '" y="54" width="' + f2(a * ONE) + '" height="26"/>' + box(top[k], 54, k, !s[k]); });
      u = 14;
      LONG.forEach(function (a, k) {
        if (!s[k]) return;
        out += box(u, 140, k, false);
        u += a * ONE;
      });
      return out + '<text class="lab" x="14" y="36">' + (vi ? "bản chép của gen" : "the copy of the gene") + '</text><text class="lab" x="14" y="124">' + (vi ? "lời nhắn" : "the message") + "</text>";
    },
  };
})());
