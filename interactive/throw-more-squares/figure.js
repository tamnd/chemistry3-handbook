/* P6, chapter 1: the chance of each share of marks for N fair squares; see figure.yaml. The chances come from Pascal's numbers, one
   from the next, and no random number is used. The colours are those of the volume (figs/P6/_p6.py), mixed with the page. */
chbFigure("throw-more-squares", (function () {
  var W = 400, H = 214, LEFT = 30, WIDE = 340, TOP = 26, FOOT = 168, MANY = "#B45309", BAND = "#0F6868", kept = {};
  function chances(n) {
    if (kept[n]) return kept[n];
    var h = n / 2, rel = [], sum = 0, k;
    rel[h] = 1;
    for (k = h; k < n; k++) rel[k + 1] = rel[k] * (n - k) / (k + 1);
    for (k = 0; k < h; k++) rel[k] = rel[n - k];
    for (k = 0; k <= n; k++) sum += rel[k];
    return (kept[n] = { rel: rel, sum: sum });
  }
  function css(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + part + '%, var(--paper, #ffffff))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function X(p) { return LEFT + WIDE * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.squares, c = chances(n), inside = 0, k;
      for (k = 0; k <= n; k++) if (100 * k >= 45 * n && 100 * k <= 55 * n) inside += c.rel[k];
      return { inside: 100 * inside / c.sum, number: Math.sqrt(n) / 2, share: 50 / Math.sqrt(n), say: n < 40 ? "wide" : n < 400 ? "between" : "narrow" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.squares, c = chances(n), out = [], w = WIDE / n * (n < 100 ? 0.8 : 1), k, x0, x1, y;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="' + X(0.45) + '" y="' + (TOP - 6) + '" width="' + (0.1 * WIDE) + '" height="' + (FOOT - TOP + 6) + '" ' + css("fill", BAND, 18) + "/>");
      for (k = 0; k <= n; k++) {
        if (c.rel[k] < 0.002) continue;
        x0 = Math.max(LEFT, X(k / n) - w / 2); x1 = Math.min(LEFT + WIDE, X(k / n) + w / 2); y = (FOOT - TOP) * c.rel[k];
        out.push('<rect x="' + t.f2(x0) + '" y="' + t.f2(FOOT - y) + '" width="' + t.f2(x1 - x0) + '" height="' + t.f2(y) + '" ' + css("fill", MANY, 75) + "/>");
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + (LEFT + WIDE + 8) + '" y2="' + FOOT + '"/>');
      [0, 25, 50, 75, 100].forEach(function (p) {
        out.push('<line class="axis" x1="' + X(p / 100) + '" y1="' + FOOT + '" x2="' + X(p / 100) + '" y2="' + (FOOT + 4) + '"/>');
        out.push(text("num", X(p / 100), FOOT + 16, p));
      });
      out.push(text("lab", X(0.5), FOOT + 34, vi ? "tỉ lệ mặt có chấm / %" : "share of marks / %"));
      out.push(text("lab", LEFT, TOP - 8, vi ? "khả năng" : "chance", "start"));
      out.push(text("lab", LEFT + WIDE, TOP - 8, n + (vi ? " mảnh giấy" : " squares"), "end"));
      return out.join("");
    }
  };
})());
