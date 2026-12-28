/* P10, chapter 6: nine published doses on powers of ten; two rungs are set beside each other. See figure.yaml. */
chbFigure("dse-dose-ladder", (function () {
  var W = 440, H = 310, X0 = 214, X1 = 372;
  var RUNGS = [      // mSv, name, time: the table "RUNGS" in figs/P10/p10-06-ladder.py
    [0.0001, "one banana, as often counted", "một quả chuối, theo cách tính quen thuộc", "years after it", "nhiều năm sau đó"],
    [0.051, "flight, Tokyo to Frankfurt", "chuyến bay Tokyo đến Frankfurt", "14 hours", "14 giờ"],
    [0.1, "X-ray of the chest", "chụp X-quang ngực", "an instant", "một khoảnh khắc"],
    [0.17, "potassium in the body", "kali trong cơ thể", "one year", "một năm"],
    [3, "natural sources, world", "nguồn tự nhiên, thế giới", "one year", "một năm"],
    [6.2, "all sources, United States", "mọi nguồn, Hoa Kỳ", "one year", "một năm"],
    [9, "typical scan (CT)", "một lần chụp CT điển hình", "an examination", "một lần khám"],
    [30, "people who left, 1986", "người đi sơ tán, 1986", "1986", "1986"],
    [120, "recovery workers", "công nhân khắc phục sự cố", "1986 to 1990", "1986 đến 1990"],
  ];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = RUNGS[v.first - 1], b = RUNGS[v.second - 1];
      return { times: Math.max(a[0], b[0]) / Math.min(a[0], b[0]), days: 365.25 * a[0] / 3, say: v.first === v.second ? "same" : a[3] === b[3] ? "fair" : v.first === 1 || v.second === 1 ? "banana" : "differ" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, p;
      function x(d) { return X0 + (X1 - X0) * (Math.log(d) / Math.LN10 + 4) / 6.3; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (p = -4; p <= 2; p += 2) {
        out.push('<path d="M' + t.f2(x(Math.pow(10, p))) + ' 12V274" stroke="' + (p === -4 ? "#374151" : "#CBD5E1") + '" stroke-width="1"/>');
        out.push('<text class="num" x="' + t.f2(x(Math.pow(10, p))) + '" y="290" text-anchor="middle">' + (p < 0 ? Math.pow(10, p).toFixed(-p) : Math.pow(10, p)) + "</text>");
      }
      out.push('<text class="num" x="' + (W - 8) + '" y="290" text-anchor="end">mSv</text>');
      for (i = 0; i < 9; i++) {
        var r = RUNGS[i], y = 258 - 29 * i, on = i + 1 === v.first ? "#1D4ED8" : i + 1 === v.second ? "#B45309" : "";
        if (on) out.push('<rect x="4" y="' + (y - 13) + '" width="432" height="27" rx="4" fill="' + on + '" fill-opacity="0.12" stroke="' + on + '" stroke-width="1.2"/>');
        out.push('<text class="num" x="10" y="' + (y + (on ? -1 : 4)) + '" text-anchor="start">' + (vi ? r[2] : r[1]) + "</text>");
        if (on) out.push('<text class="num" x="10" y="' + (y + 11) + '" text-anchor="start" fill-opacity="0.75">' + (vi ? r[4] : r[3]) + "</text>");
        out.push('<path d="M' + X0 + " " + y + "H" + t.f2(x(r[0])) + '" stroke="' + (on || "#0F766E") + '" stroke-width="3"/>');
        out.push('<circle cx="' + t.f2(x(r[0])) + '" cy="' + y + '" r="5" fill="' + (on || "#0F766E") + '"/>');
        out.push('<text class="num" x="' + t.f2(x(r[0]) + 10) + '" y="' + (y + 4) + '" text-anchor="start">' + (r[0] === 3 ? "3.0" : r[0]) + "</text>");
      }
      return out.join("");
    },
  };
})());
