/* F2, chapter 14: a report with five fields. The fields open one after the other; a closed field shows only its name. */
chbFigure("report-in-five-fields", (function () {
  var W = 440, H = 300, ROW = 52, TOP = 34;
  var COLOURS = ["#5F6B7A", "#B3471B", "#A87614", "#0F6868", "#3B78A8"];
  var TEXT = {
    en: {
      page: "Report", name: "no name is needed", closed: "What would you write here?",
      heads: [["What happened"], ["What could", "have happened"], ["Why it had", "looked normal"], ["What is repaired"], ["Who is told"]],
      lines: [["Tuesday, 3 p.m., room 12. A full bottle of acetone", "fell from the edge of the bench. Nobody was hurt."],
        ["Two metres further on a hot plate was switched on.", "The vapour could have caught fire."],
        ["Bottles stand at the edge: the shelf is full of", "empty boxes. One was caught a week ago."],
        ["The boxes go to the cellar by Friday.", "On Monday somebody looks."],
        ["The group, the rooms next door,", "the safety office."]],
    },
    vi: {
      page: "Báo cáo", name: "không cần ghi tên ai", closed: "Bạn sẽ viết gì ở đây?",
      heads: [["Chuyện gì", "đã xảy ra"], ["Chuyện gì đã", "có thể xảy ra"], ["Vì sao trước đó", "trông bình thường"], ["Sửa điều gì"], ["Báo cho ai"]],
      lines: [["Thứ Ba, 15 giờ, phòng 12. Một chai acetone đầy", "rơi khỏi mép bàn. Không ai bị thương."],
        ["Cách đó hai mét có một bếp đun đang bật.", "Hơi acetone đã có thể bén lửa."],
        ["Chai đứng ở mép bàn vì kệ đầy hộp rỗng.", "Tuần trước đã có người đỡ kịp một chai."],
        ["Chậm nhất thứ Sáu, chuyển các hộp xuống kho.", "Thứ Hai có người kiểm tra lại."],
        ["Cả nhóm, các phòng bên cạnh,", "phòng an toàn."]],
    },
  };

  function rows(x, y, list, extra) {
    return list.map(function (s, i) {
      return '<text class="lab" x="' + x + '" y="' + (y + (i - (list.length - 1) / 2) * 16 + 4) + '"' + extra + ">" + s + "</text>";
    }).join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { left: 5 - v.open, say: v.open === 5 ? "done" : "ask" + (v.open + 1) };
    },
    draw: function (v, m, t) {
      var s = TEXT[t.lang === "vi" ? "vi" : "en"], out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], i, y;
      out.push('<text class="lab" x="12" y="22" font-weight="bold">' + s.page + "</text>");
      out.push('<text class="num" x="' + (W - 12) + '" y="22" text-anchor="end">' + s.name + "</text>");
      for (i = 0; i < 5; i += 1) {
        y = TOP + i * ROW;
        out.push('<rect x="4" y="' + y + '" width="' + (W - 8) + '" height="' + ROW + '"' + (i < v.open ? ' class="bg"' : ' fill="#7A828C" fill-opacity="0.13"') + ' stroke="#7A828C" stroke-width="1"/>');
        out.push('<rect x="4" y="' + y + '" width="22" height="' + ROW + '" fill="' + COLOURS[i] + '"/>');
        out.push('<text class="lab" x="15" y="' + (y + ROW / 2 + 4) + '" text-anchor="middle" style="fill:#fff;stroke:none">' + (i + 1) + "</text>");
        out.push(rows(33, y + ROW / 2, s.heads[i], ' style="fill:' + COLOURS[i] + '"'));
        if (i < v.open) {
          out.push(rows(142, y + ROW / 2, s.lines[i], ""));
        } else if (i === v.open) {
          out.push(rows(142, y + ROW / 2, [s.closed], ' font-style="italic"'));
        }
      }
      return out.join("");
    },
  };
})());
