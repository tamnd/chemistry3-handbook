/* F6, chapter 3: eight pieces from the speech of Themistius, sorted one after the other into done, seen and thought. */
chbFigure("colour-the-page", (function () {
  var W = 506, H = 292, TOP = 20, ROW = 29, KINDS = "DSTTSSST";
  var LINES = ["a piece of green Wood burning in a Chimney", "the smoake by ascending to the top of the chimney", "like a River losing it self in the Sea",
    "sufficiently manifests to what Element it belongs", "The water in its own form boyling and hissing at the ends", "betrayes it self to more than one of our senses",
    "the ashes by their weight, their firiness", "put it past doubt that they belong to the Element of Earth"];
  var WORDS = { en: { D: "D done", S: "S seen", T: "T thought", next: "Which letter does this piece get?" }, vi: { D: "L làm", S: "T thấy", T: "N nghĩ", next: "Mảnh này được chữ nào?" } };
  var LETTERS = { en: { D: "D", S: "S", T: "T" }, vi: { D: "L", S: "T", T: "N" } };
  var LINES_VI = ["một mẩu Gỗ tươi đang cháy trong Lò sưởi", "khói bay lên đến đầu ống khói", "như một Dòng sông tan mình vào Biển",
    "đủ tỏ rõ nó thuộc về Nguyên tố nào", "Nước giữ nguyên dạng của mình, sôi và xèo xèo ở hai đầu", "để lộ mình ra cho nhiều giác quan của ta",
    "tro, qua trọng lượng của nó, qua tính lửa của nó", "khiến ta hết nghi ngờ rằng nó thuộc về Nguyên tố Đất"];

  function badge(kind, x, y, t) {
    var a = t.f2(x), b = t.f2(y);
    if (kind === "D") return '<circle class="box" r="11" cx="' + a + '" cy="' + b + '"/>';
    if (kind === "S") return '<rect class="box" x="' + t.f2(x - 10) + '" y="' + t.f2(y - 10) + '" width="20" height="20"/>';
    return '<path class="box" d="M' + a + " " + t.f2(y - 13) + "L" + t.f2(x + 13) + " " + b + "L" + a + " " + t.f2(y + 13) + "L" + t.f2(x - 13) + " " + b + 'Z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.step), c = { D: 0, S: 0, T: 0 }, i;
      for (i = 0; i < n; i += 1) c[KINDS.charAt(i)] += 1;
      return { done: c.D, seen: c.S, thought: c.T, say: n === 0 ? "start" : n === 8 ? "all" : { D: "done", S: "seen", T: "thought" }[KINDS.charAt(n - 1)] };
    },
    draw: function (v, m, t) {
      var n = Math.round(v.step), w = WORDS[t.lang] || WORDS.en, letters = LETTERS[t.lang] || LETTERS.en, lines = t.lang === "vi" ? LINES_VI : LINES, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y, kind;
      for (i = 0; i < 8; i += 1) {
        y = TOP + ROW * i;
        kind = KINDS.charAt(i);
        if (i === n) out.push('<rect class="fill-soft" x="40" y="' + (y - 13) + '" width="' + (W - 44) + '" height="26"/>');
        out.push('<text class="lab" x="48" y="' + (y + 4) + '" text-anchor="start">' + lines[i] + "</text>");
        if (i < n) out.push(badge(kind, 20, y, t) + '<text class="lab" x="20" y="' + (y + 4) + '" text-anchor="middle">' + letters[kind] + "</text>");
        else out.push('<text class="lab" x="20" y="' + (y + 4) + '" text-anchor="middle">?</text>');
      }
      y = TOP + ROW * 8 + 12;
      out.push('<line class="line" x1="40" y1="' + (y - 22) + '" x2="' + (W - 4) + '" y2="' + (y - 22) + '"/>');
      for (i = 0; i < 3; i += 1) out.push('<text class="lab" x="' + (48 + 120 * i) + '" y="' + (y + 6) + '" text-anchor="start">' + w["DST".charAt(i)] + "</text>");
      if (n < 8) out.push('<text class="lab" x="48" y="' + (y + 24) + '" text-anchor="start">' + w.next + "</text>");
      return out.join("");
    },
  };
})());
