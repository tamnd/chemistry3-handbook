/* F6, chapter 14: a line of thanks grows. The reader takes in one person after the other, and each task gets the names of those who
   did it. The still picture is f6-14-line-of-thanks. */
chbFigure("line-of-thanks", (function () {
  var BLUE = "#1D4ED8", ORANGE = "#B45309", GREY = "#6B7280";
  var TASKS = [["find the mould, keep it", "tìm ra nấm mốc, giữ nó"], ["lead the group", "dẫn dắt nhóm"], ["get the substance out", "tách chất ấy ra"], ["make the vessels", "làm ra các bình"], ["watch the mice at night", "canh chuột ban đêm"],
    ["test on animals", "thử trên động vật"], ["treat patients", "chữa cho bệnh nhân"], ["grow the mould", "nuôi nấm mốc"], ["burn the pots", "nung các bình"]];
  // the short name on the tile, the tasks, and how many people with a name it brings
  var HANDS = [["Fleming", [0], 1], ["Howard Florey", [1], 1], ["Chain", [2], 1], ["Heatley", [2, 3, 4], 1], ["Jennings", [5], 1], ["M. E. Florey", [6], 1], ["six women", [7], 6], ["", [8], 0]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " 76%, var(--ink, #1a1a1a))" + '"'; }
  return {
    view: "0 0 540 212",
    model: function (v) {
      var got = {}, people = 0, k;
      for (k = 0; k < v.hands; k++) { people += HANDS[k][2]; if (HANDS[k][2]) HANDS[k][1].forEach(function (j) { got[j] = 1; }); }
      k = Object.keys(got).length;
      return { people: people, named: k, open: 9 - k, say: "h" + v.hands };
    },
    draw: function (v, m, t) {
      var i = t.lang === "vi" ? 1 : 0, out = ['<rect class="bg" x="0" y="0" width="540" height="212"/>'], k, x, y, names, fresh, sought;
      function text(x, y, words, bold, grey) { out.push('<text class="lab" style="font-size:' + (bold ? 14 : 12) + "px" + (bold ? ";font-weight:bold" : "") + (grey ? ";opacity:0.8" : "") + '" text-anchor="middle" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"); }
      for (k = 0; k < 9; k++) {
        x = 10 + 175 * (k % 3); y = 8 + 67 * Math.floor(k / 3); names = []; fresh = false; sought = k === 8 && v.hands === 8;
        HANDS.slice(0, v.hands).forEach(function (h, n) { if (h[1].indexOf(k) >= 0) { if (h[2]) names.push(h[2] === 6 && i ? "sáu phụ nữ" : h[0]); if (n === v.hands - 1) fresh = true; } });
        out.push('<rect x="' + x + '" y="' + y + '" width="168" height="60" rx="5" stroke-width="' + (fresh ? 3 : 1.4) + '" ' + (names.length ? 'fill="' + BLUE + '" fill-opacity="0.12" ' : 'fill="none" stroke-dasharray="5 4" ') + ink("stroke", fresh ? ORANGE : names.length ? BLUE : GREY) + "/>");
        text(x + 84, y + 21, TASKS[k][i], false, !names.length);
        text(x + 84, y + 46, names.length ? names.join(", ") : sought ? (i ? "không tìm thấy tên" : "no name found") : "?", true, !names.length);
      }
      return out.join("");
    }
  };
})());
