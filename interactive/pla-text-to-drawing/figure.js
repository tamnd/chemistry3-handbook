/* T1, chapter 1: the text about a waterworks becomes a flow sheet, one sentence at a time; see figure.yaml. */
chbFigure("pla-text-to-drawing", (function () {
  var W = 460, H = 210, Y = 100, OCHRE = "#B45309", RED = "#D9480F";
  var SAY = ["empty", "river", "mix", "basin", "mud", "sand", "flakes", "town", "test"];
  /* A box: middle, sentence that brings it, English, Vietnamese, sentence that tells its verb. */
  var BOX = [[120, 2, "mix", "trộn", 2], [230, 3, "settle", "lắng", 4], [340, 5, "filter", "lọc", 5]];
  /* A stream: from x, y to x, y; the diamond; the words; English; Vietnamese; leaves for good; one end outside. */
  var WAY = [
    [18, Y, 92, Y, 50, Y, 46, 78, "river water", "nước sông", 0, 1],
    [120, 28, 120, 82, 120, 50, 134, 40, "salt solution", "dung dịch muối", 0, 1],
    [148, Y, 202, Y, 173, Y, 175, 78, "cloudy water", "nước đục", 0, 0],
    [230, 118, 230, 180, 230, 145, 242, 178, "mud", "bùn", 1, 1],
    [258, Y, 312, Y, 283, Y, 285, 78, "settled water", "nước đã lắng", 0, 0],
    [340, 118, 340, 180, 340, 145, 352, 178, "flakes", "bông cặn", 1, 1],
    [368, Y, 442, Y, 402, Y, 412, 78, "clear water", "nước trong", 0, 1]];
  function text(x, y, s, side, extra) { return '<text class="num" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function streams(n) { return Math.min(n, WAY.length); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.n), ends = 0, i;
      for (i = 0; i < streams(n); i++) ends += WAY[i][11];
      return { boxes: BOX.filter(function (b) { return n >= b[1]; }).length, streams: streams(n), ends: ends, say: SAY[n] };
    },
    draw: function (v, m, t) {
      var n = Math.round(v.n), vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      BOX.forEach(function (b) {
        if (n < b[1]) return;
        var done = n >= b[4];
        out += '<rect class="axis" x="' + (b[0] - 28) + '" y="82" width="56" height="36"' + (done ? "" : ' stroke-dasharray="3 3"') + ' style="stroke-width:1.4"/>';
        out += text(b[0], 104, done ? b[vi ? 3 : 2] : "?", "middle", ' style="font-size:12px"');
        if (n === 8) out += '<path d="M' + (b[0] + 14) + " 70l4 5l8 -11" + '" fill="none" stroke="#15803D" stroke-width="2.4"/>';
      });
      WAY.slice(0, streams(n)).forEach(function (w, k) {
        var x = w[2], y = w[3], flat = w[1] === w[3], now = k === n - 1, ink = now ? RED : w[10] ? OCHRE : "";
        var paint = (ink ? 'stroke="' + ink + '" style="stroke:' + ink + ";stroke-width:" : 'style="stroke-width:') + (now ? 2.4 : 1.5) + '"';
        out += '<line class="axis" x1="' + w[0] + '" y1="' + w[1] + '" x2="' + x + '" y2="' + y + '" ' + paint + "/>";
        out += '<path class="axis" d="' + (flat ? "M" + (x - 7) + " " + (y - 4) + "L" + x + " " + y + "L" + (x - 7) + " " + (y + 4) : "M" + (x - 4) + " " + (y - 7) + "L" + x + " " + y + "L" + (x + 4) + " " + (y - 7)) + '" ' + paint + "/>";
        if (w[10]) out += '<line class="axis" x1="' + (x - 8) + '" x2="' + (x + 8) + '" y1="' + (y + 1) + '" y2="' + (y + 1) + '" ' + paint + "/>";
        out += '<path class="bg" d="M' + w[4] + " " + (w[5] - 11) + "l11 11l-11 11l-11 -11z" + '"/><path class="axis" d="M' + w[4] + " " + (w[5] - 11) + "l11 11l-11 11l-11 -11z" + '"/>';
        out += text(w[4], w[5] + 4, String(k + 1)) + text(w[6], w[7], w[vi ? 9 : 8], w[10] || k === 1 ? "start" : "middle");
      });
      return out;
    },
  };
})());
