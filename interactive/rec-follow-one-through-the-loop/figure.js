/* T1, chapter 5: a hundred molecules go round a loop, one in five reacts in each pass, and you watch a marked one; see figure.yaml. */
chbFigure("rec-follow-one-through-the-loop", (function () {
  var W = 480, H = 270, X = 0.2, LUCK = 7, GREEN = "#0F766E", NEW = "#D9480F", ROUND = "#6D28D9";
  function left(n) { return Math.round(100 * Math.pow(1 - X, n)); }
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '" style="font-size:12px' + (extra || "") + '">' + s + "</text>"; }
  function line(d, colour, wide) { return '<path d="' + d + '" fill="none" ' + (colour ? 'stroke="' + colour + '"' : 'class="axis"') + ' stroke-width="' + (wide || 1.8) + '"/>'; }
  /* The place k of the grid holds the molecule number (37 k + 12) mod 100. Molecule j reacts in the first round n with j >= left(n). The marked one is the first of round 7. */
  var MARKED = left(LUCK);
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.round);
      return { used: 100 * (1 - Math.pow(1 - X, n)), fresh: n ? 100 * X * Math.pow(1 - X, n - 1) : 0, chance: 100 * X, say: n === 0 ? "start" : n < LUCK ? "round" : n === LUCK ? "lucky" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.round), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x, y, j, state;
      for (k = 0; k < 100; k += 1) {
        j = (37 * k + 12) % 100;
        x = 24 + 20 * (k % 10); y = 44 + 20 * Math.floor(k / 10);
        state = j < left(n) ? 0 : n && j < left(n - 1) ? 2 : 1;
        out += '<circle cx="' + x + '" cy="' + y + '" r="7" ' + (state ? 'fill="' + (state === 2 ? NEW : GREEN) + '" fill-opacity="' + (state === 2 ? 0.75 : 0.45) + '" stroke="' + (state === 2 ? NEW : GREEN) + '"' : 'class="axis"') + "/>";
        if (j === MARKED) out += '<circle cx="' + x + '" cy="' + y + '" r="11" fill="none" stroke="' + ROUND + '" stroke-width="2.6"/>';
      }
      out += text(114, 20, vi ? (n ? "100 phân tử, sau vòng " + n : "100 phân tử, trước vòng đầu") : n ? "100 molecules, after round " + n : "100 molecules, before round 1");
      out += '<circle cx="256" cy="204" r="6" class="axis"/>' + text(268, 208, vi ? "chưa phản ứng" : "not yet", "start");
      out += '<circle cx="256" cy="224" r="6" fill="' + NEW + '" fill-opacity="0.75"/>' + text(268, 228, vi ? "vừa phản ứng ở vòng này" : "reacted in this round", "start");
      out += '<circle cx="256" cy="244" r="6" fill="' + GREEN + '" fill-opacity="0.45"/>' + text(268, 248, vi ? "đã phản ứng từ trước" : "reacted before", "start");
      out += line("M244 100H332M396 100H456M456 100V46H276V94M272 88L276 95L280 88", null, 1.6) + '<rect class="axis" x="332" y="80" width="64" height="40"/>' + text(364, 104, vi ? "phản ứng" : "react");
      out += line("M426 100V152M422 145L426 152L430 145", GREEN) + text(420, 170, vi ? "amoniac" : "ammonia");
      out += text(366, 36, vi ? "quay lại" : "comes back");
      var back = n > 0 && n < LUCK, made = n >= LUCK;
      out += '<circle cx="' + (made ? 426 : back ? 320 : 254) + '" cy="' + (made ? 132 : back ? 46 : 100) + '" r="6" fill="' + ROUND + '"/>';
      return out + text(256, 186, vi ? (made ? "phân tử đánh dấu: phản ứng ở vòng 7" : "phân tử đánh dấu: còn trong vòng") : made ? "the marked one: it reacted in round 7" : "the marked one: still on its way", "start", ";fill:" + ROUND);
    },
  };
})());
