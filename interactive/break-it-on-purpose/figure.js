/* Q2, chapter 13: five ways to break a folder and the words of the program that checks it. See figure.yaml.
   The still twin is figs/Q2/q2-13-break-it-on-purpose.py. */
chbFigure("break-it-on-purpose", (function () {
  var W = 440, H = 340, GOOD = "#166534", BAD = "#BE123C", SAY = ["whole", "digits", "lost", "seeds", "hidden", "question"], HOLES = [0, 2, 2, 1, 0, 0];
  var FILES = ["first-page.txt", "input.txt", "raw/seed-1.txt", "raw/seed-2.txt", "raw/seed-3.txt", "table.txt", "versions.txt"];
  var TOUCHED = [[], [2], [6], [1], [2, 5], [1]];     // the files that somebody changed, for each way
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, col) {
    return (col ? "<g " + ink("fill", col) + ">" : "") + '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start">' + s + "</text>" + (col ? "</g>" : "");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { holes: HOLES[v.way], say: SAY[v.way] }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], w = v.way;
      out.push(text(40, 18, vi ? "tệp" : "file"), text(200, 18, vi ? "chương trình nói" : "the program says"));
      FILES.forEach(function (f, i) {
        var y = 46 + 27 * i, hit = TOUCHED[w].indexOf(i) >= 0, gone = w === 2 && i === 6;
        var word = w === 1 && i === 2 ? "changed" : gone ? "missing" : "ok";
        out.push("<rect " + ink("stroke", hit ? BAD : "#6B7280") + ' fill="none" stroke-width="' + (hit ? 2 : 1) + '"' + (gone ? ' stroke-dasharray="4 3"' : "") + ' x="14" y="' + (y - 13) + '" width="15" height="18" rx="2"/>');
        out.push(text(40, y, f), text(200, y, word, word === "ok" ? GOOD : BAD));
        if (hit) out.push(text(300, y, w === 5 ? (vi ? "sai từ ngày đầu" : "wrong from day 1") : gone ? (vi ? "bị mất" : "lost") : (vi ? "có người sửa" : "a hand was here"), BAD));
      });
      [["seed?", w === 3 ? "NOT FOUND" : "1 2 3", w === 3], ["version?", w === 2 ? "NOT FOUND" : "go1.27.5", w === 2],
       ["table again?", w === 1 ? "ANOTHER ONE" : "the same", w === 1]].forEach(function (r, i) {
        out.push(text(40, 246 + 25 * i, r[0]), text(200, 246 + 25 * i, r[1], r[2] ? BAD : GOOD));
      });
      out.push('<line stroke="currentColor" stroke-opacity="0.4" x1="14" y1="226" x2="426" y2="226"/>');
      out.push(text(200, 326, m.holes + " holes", m.holes ? BAD : GOOD));
      if (w > 3) out.push(text(300, 326, vi ? "không tìm thấy" : "nothing found", BAD));
      return out.join("");
    },
  };
})());
