/* F6, chapter 13: the powder does nothing, four of the eight mice are tough, and chance deals the powder to four. Each deal is one of the
   seventy ways, all with the same chance. The numbers of an evening come from a fixed row, so that an evening can be looked at again. */
chbFigure("shuffle-the-mice", (function () {
  var VIOLET = "#7C3AED", ORANGE = "#B45309", GREY = "#6B7280", WAYS = [], SHARE = [1, 16, 36, 16, 1], a, b, c, d;
  for (a = 0; a < 5; a++) { for (b = a + 1; b < 6; b++) { for (c = b + 1; c < 7; c++) { for (d = c + 1; d < 8; d++) { WAYS.push([a, b, c, d]); } } } }
  function ink(kind, hex, more) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + (more ? ";" + more : "") + '"'; }
  function tough(way) { return way.filter(function (m) { return m < 4; }).length; }
  /* All deals of one evening: the counts of 0 to 4 tough mice with powder, and the last way. */
  function deal(evening, n) {
    var x = 1000 * evening + 7, sum = [0, 0, 0, 0, 0], last = null, i;
    for (i = 0; i < 5; i++) { x = x * 16807 % 2147483647; }
    for (i = 0; i < n; i++) { x = x * 16807 % 2147483647; last = WAYS[Math.floor(70 * x / 2147483647)]; sum[tough(last)]++; }
    return { sum: sum, last: last };
  }
  return {
    view: "0 0 540 290",
    model: function (v) {
      var r = deal(v.evening, v.deals);
      return { hits: r.sum[4], hope: v.deals / 70, say: v.deals === 0 ? "start" : tough(r.last) === 4 ? "hit" : r.sum[4] ? "some" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="540" height="290"/>'], r = deal(v.evening, v.deals), top, k, x, h;
      function text(x, y, words, side, bold) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + '" text-anchor="' + side + '" x="' + x + '" y="' + y + '">' + words + "</text>"); }
      text(14, 24, v.deals ? (vi ? "lần chia thứ " : "deal number ") + v.deals : (vi ? "tám con chuột" : "eight mice"), "start", true);
      [vi ? "bốn con khoẻ sẵn: đằng nào cũng sống" : "four tough ones: they live anyhow", vi ? "bốn con còn lại" : "the other four"].forEach(function (words, row) {
        var y = 78 + 84 * row, i, on;
        text(14, y - 30, words, "start");
        for (i = 0; i < 4; i++) {
          on = r.last && r.last.indexOf(4 * row + i) >= 0; x = 32 + 48 * i;
          out.push('<path d="M' + (x - 15) + " " + (y + 11) + "q-8 -2 -6 -10M" + (x - 15) + " " + (y + 12) + "a15 14 0 0 1 28 -7l8 4l-4 3z" + '" stroke-width="1.6" fill="' + (on ? VIOLET : "none") + '" fill-opacity="0.45" ' + ink("stroke", on ? VIOLET : GREY) + "/>");
          out.push('<circle cx="' + (x + 7) + '" cy="' + (y - 4) + '" r="4.5" fill="' + (on ? VIOLET : "none") + '" fill-opacity="0.45" stroke-width="1.4" ' + ink("stroke", on ? VIOLET : GREY) + "/>");
        }
      });
      text(14, 212, vi ? "tô màu: được bột" : "filled: gets the powder", "start");
      text(14, 230, vi ? "bột không có tác dụng gì" : "the powder does nothing", "start");
      top = Math.max(4, Math.max.apply(null, r.sum), v.deals * 36 / 70);
      text(236, 24, vi ? "số lần chia, theo số con khoẻ sẵn được bột" : "deals, by the number of tough mice with powder", "start", true);
      for (k = 0; k < 5; k++) {
        x = 246 + 57 * k; h = 180 * r.sum[k] / top;
        out.push('<rect x="' + x + '" y="' + (240 - h).toFixed(1) + '" width="40" height="' + h.toFixed(1) + '" fill="' + (k === 4 ? ORANGE : VIOLET) + '" fill-opacity="0.4" stroke-width="1.2" ' + ink("stroke", k === 4 ? ORANGE : VIOLET) + "/>");
        if (v.deals) {
          h = 180 * v.deals * SHARE[k] / 70 / top;
          out.push('<line x1="' + (x - 5) + '" x2="' + (x + 45) + '" y1="' + (240 - h).toFixed(1) + '" y2="' + (240 - h).toFixed(1) + '" stroke-width="1.8" stroke-dasharray="4 3" ' + ink("stroke", GREY) + "/>");
        }
        text(x + 20, 240 - 180 * r.sum[k] / top - 6, String(r.sum[k]), "middle", true);
        text(x + 20, 257, String(k), "middle");
      }
      out.push('<line x1="236" x2="526" y1="240" y2="240" stroke-width="1.4" ' + ink("stroke", GREY) + "/>");
      text(236, 278, vi ? "nét đứt: số lần dự đoán, theo 1, 16, 36, 16, 1 trên 70" : "dashed: what one may expect, 1, 16, 36, 16, 1 of 70", "start");
      return out.join("");
    }
  };
})());
