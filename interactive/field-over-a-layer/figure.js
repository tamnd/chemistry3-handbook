/* M2, chapter 6: a plus ion at the height h over a minus ion of one flat layer of salt, and how strongly the whole layer pulls it.
   The energy is a sum of waves over the layer. The still twin is figs/M2/m2-06-sums-that-arrive.py. */
chbFigure("field-over-a-layer", (function () {
  var W = 460, H = 300, S = 38, Y = 236, WARM = "#B45309", COOL = "#1D4ED8", GREEN = "#0F6868", OUT = 138935 / 282;
  function pull(h) {
    var s = 0, i, j, k;
    for (i = 1; i < 32; i += 2) for (j = 1; j < 32; j += 2) { k = Math.PI * Math.sqrt(i * i + j * j); s += 8 * Math.PI / k * Math.exp(-k * h); }
    return s;
  }
  function gx(h) { return 275 + 60 * (h - 0.4); }
  function gy(e) { return 236 - 190 * e; }
  function ball(x, y, plus) {
    var ink = plus ? WARM : COOL, r = (plus ? 0.28 : 0.44) * S, q = 'cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" ';
    return "<circle " + q + 'r="' + r.toFixed(1) + '" style="fill:color-mix(in srgb, ' + ink + ' 40%, var(--bg, #fff));stroke:' + ink + '" stroke-width="1.4"/>' +
      '<text class="lab" text-anchor="middle" x="' + x.toFixed(1) + '" y="' + (y + 5).toFixed(1) + '">' + (plus ? "+" : "\u2212") + "</text>";
  }
  function word(x, y, s, anchor) { return '<text class="lab" text-anchor="' + (anchor || "middle") + '" x="' + x + '" y="' + y + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = pull(v.h);
      return { part: 100 * e * v.h, kj: OUT * e, say: v.h < 0.75 ? "near" : v.h < 1.6 ? "step" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = "", d = "", i, h, x = 32 + 2 * S, y = Y - v.h * S * 1.6;
      for (i = 0; i < 6; i++) s += ball(32 + S * i, Y, i % 2 === 1);
      s += '<line class="grid" x1="' + x + '" y1="' + (Y - 18) + '" x2="' + x + '" y2="' + (y + 12).toFixed(1) + '" stroke-dasharray="3 3"/>' + ball(x, y, true);
      for (h = 0.4; h <= 3.001; h += 0.05) d += (d ? "L" : "M") + gx(h).toFixed(1) + " " + gy(pull(h)).toFixed(1);
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' + s +
        '<line class="grid" x1="275" y1="236" x2="440" y2="236"/><line class="grid" x1="275" y1="236" x2="275" y2="36"/>' +
        '<path d="' + d + '" fill="none" stroke-width="2.4" style="stroke:color-mix(in srgb, ' + GREEN + ' 78%, var(--ink, #1a1a1a))"/>' +
        '<circle cx="' + gx(v.h).toFixed(1) + '" cy="' + gy(pull(v.h)).toFixed(1) + '" r="5" fill="' + GREEN + '"/>' +
        word(335, 24, vi ? "lực hút của cả lớp" : "pull of the whole layer") + word(gx(1), 254, "1") + word(gx(2), 254, "2") + word(gx(3), 254, "3") +
        word(357, 276, vi ? "độ cao (bước)" : "height (steps)") + word(127, 276, vi ? "một lớp muối phẳng" : "one flat layer of salt");
    },
  };
})());
