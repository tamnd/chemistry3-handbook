/* M2, chapter 11: a line of eight positive ions and one empty place. In each step one ion moves one place to the right, and the empty place goes to the left.
   The still twin is m2-11-everybody-moves-one-step in figs/M2/m2-11-steps.py. */
chbFigure("everybody-moves-one-step", (function () {
  var W = 460, H = 236, S = 46, X0 = 46, Y0 = 118, N = 8, CATION = "#C2410C", ANION = "#1E6091", GREY = "#9CA3AF";
  function mix(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function pale(hex, part) { return "fill:color-mix(in srgb, " + hex + " " + part + "%, var(--bg, #fff));" + mix("stroke", hex); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { ions: v.n, gap: v.n === 0 ? 0 : -v.n, charge: v.n, say: v.n === 0 ? "start" : v.n < N ? "middle" : "end" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, k, x, hole = N - v.n;
      function word(x, y, s, a) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
      function arrow(x0, x1, y, hex) { return '<line x1="' + x0 + '" y1="' + y + '" x2="' + (x1 - 6) + '" y2="' + y + '" style="stroke-width:1.8;' + mix("stroke", hex) + '"/><polygon points="' + x1 + "," + y + " " + (x1 - 9) + "," + (y - 5) + " " + (x1 - 9) + "," + (y + 5) + '" style="' + mix("fill", hex) + '"/>'; }
      for (i = 0; i <= N; i++) {
        x = X0 + S * i;
        for (k = -1; k <= 1; k += 2) out += '<circle cx="' + x + '" cy="' + (Y0 + 44 * k) + '" r="21" style="stroke-width:1.1;' + pale(ANION, 18) + '"/>' + word(x, Y0 + 44 * k + 5, "\u2212");
      }
      for (i = 0; i <= N; i++) {
        x = X0 + S * i;
        if (i === hole) { out += '<circle cx="' + x + '" cy="' + Y0 + '" r="14" style="fill:none;stroke-width:1.8;stroke-dasharray:4 3;' + mix("stroke", CATION) + '"/>'; continue; }
        out += '<circle cx="' + x + '" cy="' + Y0 + '" r="14" style="stroke-width:1.2;' + pale(CATION, i > hole ? 85 : 32) + '"/>' + word(x, Y0 + 5, i < hole ? i + 1 : i);
      }
      out += arrow(150, 310, 22, GREY) + word(230, 45, vi ? "điện trường đẩy điện tích dương" : "the field pushes positive charge");
      return out + word(W / 2, H - 18, v.n === 0 ? (vi ? "chưa ion nào nhảy" : "no ion has moved") : (vi ? "ion màu đậm đã đi đúng một bước" : "each dark ion has made one step"));
    }
  };
})());
