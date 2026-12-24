/* F6, chapter 2: five clues for the age of one invented book, one after the other. */
chbFigure("date-the-book", (function () {
  var W = 460, H = 270, LEFT = 214, RIGHT = 444, TOP = 14, ROW = 34, FOOT = 232, LOW = 750, HIGH = 1300;
  var CLUES = [[LOW, 1250], [860, HIGH], [LOW, 987], [LOW, 925], [LOW, 815]];
  var NAMES = {
    en: ["the copy is dated 1250", "it quotes a translation of 860", "a list of 987 names it", "a writer who died in 925 quotes it", "title page: a man who died in 815"],
    vi: ["bản chép ghi năm 1250", "trích một bản dịch năm 860", "có tên trong danh mục năm 987", "người mất năm 925 trích sách này", "trang bìa: một người mất năm 815"],
  };

  function px(y) { return LEFT + (RIGHT - LEFT) * (y - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.clues), a = LOW, b = HIGH, i;
      for (i = 0; i < n; i += 1) { a = Math.max(a, CLUES[i][0]); b = Math.min(b, CLUES[i][1]); }
      return { first: a, last: b, years: Math.max(0, b - a), say: n === 0 ? "none" : n === 1 ? "copy" : n === 5 ? "clash" : n === 4 ? "narrow" : "more" };
    },
    draw: function (v, m, t) {
      var n = Math.round(v.clues), names = NAMES[t.lang] || NAMES.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y;
      for (i = 800; i <= 1300; i += 100) {
        out.push('<line class="grid" x1="' + t.f2(px(i)) + '" y1="' + TOP + '" x2="' + t.f2(px(i)) + '" y2="' + FOOT + '"/>');
        if (i % 200 === 0) out.push('<text class="num" x="' + t.f2(px(i)) + '" y="' + (FOOT + 17) + '" text-anchor="middle">' + i + "</text>");
      }
      out.push('<line class="axis" x1="' + LEFT + '" y1="' + FOOT + '" x2="' + RIGHT + '" y2="' + FOOT + '"/>');
      for (i = 0; i < n; i += 1) {
        y = TOP + ROW * i + 4;
        out.push('<text class="lab" x="8" y="' + (y + 14) + '" text-anchor="start">' + names[i] + "</text>");
        out.push('<rect class="fill-soft" x="' + t.f2(px(CLUES[i][0])) + '" y="' + y + '" width="' + t.f2(px(CLUES[i][1]) - px(CLUES[i][0])) + '" height="18"/>');
      }
      y = TOP + ROW * 5 + 10;
      out.push('<text class="lab" x="8" y="' + (y + 15) + '" text-anchor="start">' + (t.lang === "vi" ? "cùng nhau còn lại" : "what they leave together") + "</text>");
      if (m.last > m.first) out.push('<rect class="fill-ink" x="' + t.f2(px(m.first)) + '" y="' + y + '" width="' + t.f2(px(m.last) - px(m.first)) + '" height="20"/>');
      else out.push('<text class="lab" x="' + (LEFT + 6) + '" y="' + (y + 15) + '" text-anchor="start">' + (t.lang === "vi" ? "không còn năm nào" : "no year is left") + "</text>");
      return out.join("");
    },
  };
})());
