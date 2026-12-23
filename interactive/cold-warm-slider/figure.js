/* O1, chapter 11: the near and the far product of hydrogen bromide and buta-1,3-diene against the time; see figure.yaml. */
chbFigure("cold-warm-slider", (function () {
  var W = 440, H = 250, R = 8.314462618e-3, BACK = 95;
  var HILLS = R * 273.15 * Math.log(71 / 29), VALLEYS = R * 313.15 * Math.log(85 / 15);
  var MARKS = [[1, "1 s", "1 s"], [60, "1 min", "1 phút"], [3600, "1 h", "1 h"], [86400, "1 day", "1 ngày"], [2592000, "30 days", "30 ngày"], [31536000, "1 year", "1 năm"]];

  function flask(celsius) {
    var T = celsius + 273.15, k = 2.083662e10 * T * Math.exp(-BACK / (R * T));
    var first = 1 / (1 + Math.exp(-HILLS / (R * T))), rest = 1 / (1 + Math.exp(VALLEYS / (R * T)));
    var rate = k * (1 - first) * (1 + rest / (1 - rest));                 // there and back again
    return { first: first, rest: rest, rate: rate, share: function (s) { return 100 * (rest + (first - rest) * Math.exp(-rate * s)); } };
  }
  function x(power) { return 54 + power * 45; }
  function y(share) { return 200 - 1.7 * share; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = flask(v.celsius), near = f.share(Math.pow(10, v.power)), way = (near / 100 - f.rest) / (f.first - f.rest);
      return { near: near, far: 100 - near, lead: Math.log((f.first - f.rest) / (0.5 - f.rest)) / f.rate / 3600,
        say: way > 0.95 ? "hills" : way < 0.05 ? "valleys" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function curve(celsius, far) {
        var f = flask(celsius), d = "", k, s;
        for (k = 0; k <= 160; k++) { s = f.share(Math.pow(10, k / 20)); d += (k ? "L" : "M") + t.f2(x(k / 20)) + " " + t.f2(y(far ? 100 - s : s)); }
        return d;
      }
      function text(cls, a, b, s, anchor, style) {
        return '<text class="' + cls + '" x="' + t.f2(a) + '" y="' + t.f2(b) + '" text-anchor="' + (anchor || "middle") + '"' + (style ? ' style="' + style + '"' : "") + ">" + s + "</text>";
      }
      [25, 50, 75, 100].forEach(function (s) { out += '<line class="grid" x1="54" x2="414" y1="' + t.f2(y(s)) + '" y2="' + t.f2(y(s)) + '"/>'; });
      [0, 25, 50, 75, 100].forEach(function (s) { out += text("num", 48, y(s) + 3.5, s, "end"); });
      out += '<path class="axis" d="M54 24V200H414"/>';
      MARKS.forEach(function (a) {
        var p = x(Math.log(a[0]) / Math.LN10);
        out += '<line class="tick" x1="' + t.f2(p) + '" x2="' + t.f2(p) + '" y1="200" y2="205"/>' + text("num", p, 218, vi ? a[2] : a[1]);
      });
      out += '<path fill="none" stroke="#1D4ED8" stroke-width="2.4" d="' + curve(v.celsius, false) + '"/>' +
        '<path fill="none" stroke="#B45309" stroke-width="2.4" stroke-dasharray="7 4" d="' + curve(v.celsius, true) + '"/>';
      var p = x(v.power);
      out += '<line class="ref" x1="' + t.f2(p) + '" x2="' + t.f2(p) + '" y1="200" y2="24"/>' +
        '<circle fill="#1D4ED8" cx="' + t.f2(p) + '" cy="' + t.f2(y(m.near)) + '" r="4.5"/><circle fill="#B45309" cx="' + t.f2(p) + '" cy="' + t.f2(y(m.far)) + '" r="4.5"/>';
      out += text("num", 54, 14, vi ? "phần của mỗi sản phẩm, %" : "share of each product, %", "start") + text("num", 234, 238, vi ? "thời gian sau khi bắt đầu" : "time after the start");
      return out + text("lab", 300, 14, vi ? "gần" : "near", "end", "fill:#1D4ED8") + text("lab", 414, 14, vi ? "xa (nét đứt)" : "far (dashed)", "end", "fill:#B45309");
    },
  };
})());
