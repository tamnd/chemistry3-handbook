/* F2, chapter 12: more and more details on the page, and the readers who can repeat the work from it; see figure.yaml. */
chbFigure("who-can-repeat", (function () {
  var W = 420, H = 270, INK = "#1F3F77", ASK = "#B3471B", OK = "#0F6868";
  var D = [["what was in it", "có những gì"], ["how much of each", "mỗi thứ bao nhiêu"], ["how much water", "bao nhiêu nước"], ["which filter", "giấy lọc nào"],
    ["two rinses, 15 mL", "tráng 2 lần, 15 mL"], ["water at 40 °C", "nước 40 °C"], ["stirred, no grain left", "khuấy đến khi hết hạt"], ["sand onto paper last", "cát lên giấy sau cùng"],
    ["dried in the open air", "để khô ngoài không khí"], ["weighed on two days", "cân trong hai ngày"], ["how the paper is folded", "cách gấp giấy lọc"], ["the tube hangs free", "cuống phễu để hở"]];
  var R = [["you, tomorrow", "bạn, ngày mai", [1, 2, 3]], ["your partner", "bạn cùng nhóm", [2, 3, 5]], ["you, in a year", "bạn, sau một năm", [1, 2, 3, 5, 6, 8]],
    ["a chemist abroad", "nhà hoá học ở xa", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]], ["a beginner", "người mới học", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function gap(r, n) { var g = r[2].filter(function (d) { return d > n; }); return g.length ? g[0] : 0; }
  function count(n) { return R.filter(function (r) { return gap(r, n) === 0; }).length; }
  function text(x, y, s, style, size) {
    return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="start" style="font-size:' + (size || 12) + "px;" + (style || "") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.lines, c = count(n);
      return { people: c, say: n === 12 ? "all" : c === 0 ? "none" : c > count(n - 1) ? "more" : "same" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect x="8" y="8" width="172" height="254" stroke-width="1" style="' + ink("stroke", "#5F6B78") + ";" + ink("fill", "#E0C46A") + ';fill-opacity:0.16"/>');
      D.forEach(function (d, i) {
        var y = 28 + 20 * i;
        out.push('<line class="grid" x1="14" y1="' + (y + 5) + '" x2="174" y2="' + (y + 5) + '"/>');
        if (i < v.lines) out.push(text(18, y, d[vi], ink("fill", INK) + ";font-style:italic"));
      });
      R.forEach(function (r, i) {
        var y = 32 + 50 * i, g = gap(r, v.lines);
        out.push('<circle cx="206" cy="' + (y - 4) + '" r="7" stroke-width="1.4" style="' + ink("stroke", g ? ASK : OK) + ";" + (g ? "fill:none" : ink("fill", OK)) + '"/>');
        out.push(text(222, y, r[vi], "font-weight:600", 13));
        out.push(text(222, y + 17, g ? (vi ? "thiếu: " : "lacks: ") + D[g - 1][vi] : (vi ? "làm lại được" : "can repeat it"), ink("fill", g ? ASK : OK)));
      });
      return out.join("");
    },
  };
})());
