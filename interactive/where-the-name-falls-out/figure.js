/* F6, chapter 14: one person of the volume goes from door to door. Below each door that is behind the person stands the mark: the name
   is there, or at the first door the work (full dot), only sometimes or late (orange ring), or missing (dashes). The still picture is f6-14-where-the-name-falls-out. */
chbFigure("where-the-name-falls-out", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280", WOOD = "#7C5A3A";
  // 2: the name stands there, 1: only sometimes or late, 0: missing; the doors are work, print, citation
  var PEOPLE = [["The Laborant of Boyle, before 1673", "Laborant của Boyle, trước năm 1673", [2, 0, 0]], ["Mrs Fulhame, 1794", "Bà Fulhame, 1794", [2, 2, 1]], ["Agnes Pockels, 1882", "Agnes Pockels, 1882", [2, 2, 1]],
    ["Stefanie Horovitz, 1914", "Stefanie Horovitz, 1914", [2, 2, 1]], ["Alice Ball, 1916", "Alice Ball, 1916", [2, 0, 1]]];
  var DOORS = [["work", "công việc"], ["print", "bản in"], ["citation", "trích dẫn"], ["schoolbook", "sách giáo khoa"]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  return {
    view: "0 0 540 250",
    model: function (v) {
      var s = PEOPLE[v.person - 1][2].slice(0, Math.min(v.door, 3));
      function count(k) { return s.filter(function (x) { return x === k; }).length; }
      return { full: count(2), part: count(1), gone: count(0), say: v.door === 4 ? "book" : "p" + v.person + "d" + v.door };
    },
    draw: function (v, m, t) {
      var i = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="540" height="250"/>'], who = PEOPLE[v.person - 1], k, x, s;
      function text(x, y, words, side, bold, grey) { out.push('<text class="lab" style="font-size:12px' + (bold ? ";font-weight:bold" : "") + (grey ? ";opacity:0.75" : "") + '" text-anchor="' + side + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      text(270, 20, who[i], "middle", true);
      for (k = 0; k < 4; k++) {
        x = 90 + 130 * k; s = who[2][k];
        text(x, 46, DOORS[k][i], "middle", k + 1 <= v.door);
        out.push('<rect x="' + (x - 24) + '" y="56" width="48" height="92" stroke-width="3" fill="' + (k + 1 <= v.door ? "none" : WOOD) + '" fill-opacity="0.35" ' + ink("stroke", WOOD) + "/>");
        if (k + 1 <= v.door) out.push('<polygon points="' + (x - 24) + ",56 " + (x - 4) + ",64 " + (x - 4) + ",154 " + (x - 24) + ',148" fill="' + WOOD + '" fill-opacity="0.35" stroke-width="1.5" ' + ink("stroke", WOOD) + "/>");
        if (k + 1 > v.door) continue;
        if (k === 3) { text(x, 186, "?", "middle", true); text(x, 206, i ? "bạn hãy xem" : "you must look", "middle"); continue; }
        out.push(s === 2 ? '<circle cx="' + x + '" cy="181" r="8" fill="' + BLUE + '"/>' : s === 1 ? '<circle cx="' + x + '" cy="181" r="7" fill="none" stroke-width="3" ' + ink("stroke", ORANGE) + '/><circle cx="' + x + '" cy="181" r="2.5" ' + ink("fill", ORANGE) + "/>" :
          '<circle cx="' + x + '" cy="181" r="8" fill="none" stroke-width="2" stroke-dasharray="4 3" ' + ink("stroke", GREY) + "/>");
        text(x, 206, k === 0 ? (i ? "việc đã được làm" : "the work is done") : s === 2 ? (i ? "có tên" : "the name is there") : s === 1 ? (i ? "thỉnh thoảng, hoặc muộn" : "sometimes, or late") : i ? "thiếu tên" : "missing", "middle");
      }
      // the person, a head over shoulders and no face, stands before the last door that is open
      x = 90 + 130 * (v.door - 1) - 48;
      s = v.door === 1 ? 2 : who[2][Math.min(v.door, 3) - 1];
      out.push('<path d="M' + (x - 15) + ",150 a15,17 0 0 1 30,0 z" + '" fill="' + BLUE + '" fill-opacity="' + (s ? 0.35 : 0.08) + '" stroke-width="2" ' + (s ? "" : 'stroke-dasharray="3 3" ') + ink("stroke", BLUE) + '/><circle cx="' + x + '" cy="123" r="8" fill="' + BLUE + '" fill-opacity="' + (s ? 0.35 : 0.08) + '" stroke-width="2" ' + (s ? "" : 'stroke-dasharray="3 3" ') + ink("stroke", BLUE) + "/>");
      text(270, 236, i ? "cửa " + v.door + " trong 4" : "door " + v.door + " of 4", "middle", false, true);
      return out.join("");
    }
  };
})());
