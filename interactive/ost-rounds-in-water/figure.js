/* T4, chapter 5: a hundred nitrogen atoms and the rounds in the tower; see figure.yaml. */
chbFigure("ost-rounds-in-water", (function () {
  var W = 440, H = 270, GAS = "#A0522D", ACID = "#1D4ED8", FOOT = 226, TOP = 46;
  function text(x, y, s, side, look) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (look ? ' style="' + look + '"' : "") + ">" + s + "</text>"; }
  function box(x, y, w, h, ink, look) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + ink + '" ' + (look || "") + "/>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { var left = 100 / Math.pow(3, v.n); return { acid: 100 - left, left: left, brought: v.n ? 2 * left : 0, say: v.n === 0 ? "none" : v.n < 4 ? "much" : "little" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', n, x, h, full = FOOT - TOP;
      out += text(8, 20, vi ? "trên 100 nguyên tử nitơ" : "of 100 nitrogen atoms", "start");
      out += box(218, 11, 11, 11, GAS) + text(234, 21, vi ? "vẫn là khí" : "still gas", "start") + box(330, 11, 11, 11, ACID) + text(346, 21, "acid", "start");
      [0, 25, 50, 75, 100].forEach(function (p) { var y = FOOT - full * p / 100; out += '<line class="grid" x1="40" y1="' + y + '" x2="' + (W - 8) + '" y2="' + y + '"/>' + text(34, y + 4, String(p), "end"); });
      for (n = 0; n <= 8; n++) {
        x = 48 + 43 * n; h = full / Math.pow(3, n);
        if (n <= v.n) out += box(x, TOP, 32, h, GAS, 'fill-opacity="0.75"') + box(x, TOP + h, 32, full - h, ACID, 'fill-opacity="0.6"');
        else out += '<rect class="grid" x="' + x + '" y="' + TOP + '" width="32" height="' + full + '" fill="none" stroke-dasharray="3 3"/>';
        out += text(x + 16, FOOT + 16, String(n), "middle", n === v.n ? "font-weight:700" : "");
      }
      return out + text(236, FOOT + 36, vi ? "số vòng trong tháp" : "rounds in the tower");
    },
  };
})());
