/* Q2, chapter 2: from a run of one minute to a larger molecule, by the law t = c K^p; see figure.yaml. */
chbFigure("guess-the-time", (function () {
  var POWERS = [3, 4, 5, 7], NAMES = ["PBE", "B3LYP", "MP2", "CCSD(T)"], COLOUR = ["#166534", "#1D4ED8", "#BE123C", "#BE123C"];
  var W = 460, H = 290, X0 = 74, X1 = 436, Y0 = 236, Y1 = 34, HIGH = 7.4;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) { return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function px(size) { return X0 + (X1 - X0) * Math.log(size) / Math.LN10; }
  function py(minutes) { return Y0 - (Y0 - Y1) * Math.log(minutes) / Math.LN10 / HIGH; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = POWERS[Math.round(v.method) - 1], h = Math.pow(v.size, p) / 60;
      return { power: p, hours: h, say: h <= 1 ? "hour" : h <= 24 ? "day" : h <= 720 ? "month" : h <= 8760 ? "year" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", j, n, me = Math.round(v.method) - 1, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', marks, sizes = [1, 2, 3, 4, 6, 8, 10];
      marks = vi ? [[1, "1 phút"], [60, "1 giờ"], [1440, "1 ngày"], [43200, "30 ngày"], [525600, "1 năm"], [5256000, "10 năm"]] : [[1, "1 min"], [60, "1 h"], [1440, "1 day"], [43200, "30 days"], [525600, "1 year"], [5256000, "10 years"]];
      for (n = 0; n < marks.length; n += 1) out += line("", X0 - 5, py(marks[n][0]), X1, py(marks[n][0]), ' stroke-width="0.6" stroke-opacity="0.45" ' + ink("stroke", "#6B7280")) + text("num", X0 - 8, py(marks[n][0]) + 4, marks[n][1], "end");
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1);
      for (n = 0; n < sizes.length; n += 1) out += line("tick", px(sizes[n]), Y0, px(sizes[n]), Y0 + 5) + text("num", px(sizes[n]), Y0 + 19, String(sizes[n]));
      out += text("num", (X0 + X1) / 2, 280, vi ? "lớn gấp mấy lần phân tử nhỏ" : "how many times as large as the small molecule") + text("num", 6, 14, vi ? "thời gian tính một năng lượng" : "time of one energy", "start");
      for (j = 0; j < 4; j += 1) out += line("", px(1), py(1), px(10), py(Math.pow(10, POWERS[j])), ' stroke-width="' + (j === me ? 2.6 : 1) + '" stroke-opacity="' + (j === me ? 1 : 0.45) + '" ' + ink("stroke", COLOUR[j]));
      out += line("", px(v.size), Y0, px(v.size), py(m.hours * 60), ' stroke-width="1" stroke-dasharray="4 3" ' + ink("stroke", COLOUR[me]));
      out += '<circle cx="' + px(v.size).toFixed(1) + '" cy="' + py(m.hours * 60).toFixed(1) + '" r="6" ' + ink("fill", COLOUR[me]) + "/>";
      out += text("num", X1, 14, NAMES[me] + (vi ? ", luỹ thừa " : ", power ") + m.power, "end", " " + ink("fill", COLOUR[me]));
      return out;
    },
  };
})());
