/* I2, chapter 12: the exchange of water on thirteen ions against a time that the reader chooses. The numbers are the table WATER in figs/I2/_i2_12.py;
   the still picture is in figs/I2/i2-12-clock.py. See figure.yaml. */
chbFigure("fast-as-you-like", (function () {
  var W = 460, H = 300, X = 40, WIDE = 388, LOW = -10, HIGH = 11, Y = 236;
  var YEAR = 365.25 * 86400, TWO = "#1D4ED8", THREE = "#BE123C", OLD = "#0E7490", NEW = "#B45309";
  // element, charge, constant in 1/s, word: 0 as measured, 1 at least so fast, 2 about
  var IONS = [["Cu", 2, 5.7e9, 0], ["Cr", 2, 1.2e8, 1], ["Mn", 2, 2.1e7, 0], ["Fe", 2, 4.4e6, 0], ["Co", 2, 3.2e6, 0], ["Ni", 2, 3.2e4, 0], ["V", 3, 5.0e2, 0],
    ["Fe", 3, 1.6e2, 0], ["V", 2, 1 / 0.011, 0], ["Al", 3, 1.0, 2], ["Cr", 3, 2.4e-6, 0], ["Rh", 3, 1 / (15 * YEAR), 0], ["Ir", 3, 1 / (300 * YEAR), 0]];
  var UNITS = [[1e-9, "ns", "ns"], [1e-6, "µs", "µs"], [1e-3, "ms", "ms"], [1, "s", "s"], [60, "min", "phút"], [3600, "h", "giờ"], [86400, "days", "ngày"], [YEAR, "years", "năm"]];
  var MARKS = [[1e-9, "1 ns", "1 ns"], [1e-6, "1 µs", "1 µs"], [1e-3, "1 ms", "1 ms"], [1, "1 s", "1 s"], [86400, "1 day", "1 ngày"], [100 * YEAR, "100 years", "100 năm"]];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>'; }
  function log10(a) { return Math.log(a) / Math.LN10; }
  function px(log) { return X + WIDE * (log - LOW) / (HIGH - LOW); }
  function name(i) { return i[0] + '<tspan dy="-6" font-size="11">' + i[1] + "+</tspan>"; }
  function long(s, t) {
    var k = 0, u, x;
    while (k < UNITS.length - 1 && s >= UNITS[k + 1][0] * 0.995) k++;
    u = UNITS[k]; x = +(s / u[0]).toPrecision(2);
    return t.num(x, x < 1 ? 2 : x < 9.95 ? 1 : 0) + " " + (t.lang === "vi" ? u[2] : u[1]);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = IONS[v.ion - 1][2], n = k * Math.pow(10, v.t), gone = -100 * Math.expm1(-n);
      return { stay: -log10(k), times: log10(n), gone: gone, say: gone < 1 ? "none" : gone > 99 ? "all" : "some" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", ion = IONS[v.ion - 1], hue = ion[1] === 2 ? TWO : THREE, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var some = Math.round(6 * m.gone / 100), j, a, x, y, word = ion[3] === 1 ? (vi ? "dưới " : "less than ") : ion[3] === 2 ? (vi ? "khoảng " : "about ") : "";
      // The ion with its six places. A place with a new molecule is a square.
      for (j = 0; j < 6; j++) {
        a = Math.PI * (j / 3 - 0.5); x = 92 + 52 * Math.cos(a); y = 84 + 52 * Math.sin(a);
        out.push(line("axis", 92 + 24 * Math.cos(a), 84 + 24 * Math.sin(a), 92 + 38 * Math.cos(a), 84 + 38 * Math.sin(a)));
        if (j < some) out.push('<rect x="' + (x - 12).toFixed(1) + '" y="' + (y - 12).toFixed(1) + '" width="24" height="24" rx="3" ' + ink("fill", NEW) + "/>");
        else out.push('<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="13" ' + ink("fill", OLD) + "/>");
      }
      out.push('<circle cx="92" cy="84" r="23" fill="#CBD5E1" stroke="#475569"/>', '<text x="92" y="89" text-anchor="middle" font-size="15" fill="#1F2328">' + name(ion) + "</text>");
      out.push(text("num", 190, 34, (vi ? "ở lại trung bình: " : "mean stay: ") + word + long(1 / ion[2], t), "start"));
      out.push(text("num", 190, 56, (vi ? "chu kì bán huỷ: " : "half-life: ") + word + long(Math.LN2 / ion[2], t), "start"));
      out.push(text("num", 190, 78, (vi ? "thời gian đã chọn: " : "chosen time: ") + long(Math.pow(10, v.t), t), "start"));
      out.push('<circle cx="197" cy="106" r="6" ' + ink("fill", OLD) + "/>", text("num", 210, 110, vi ? "nước ban đầu" : "the first water", "start"));
      out.push('<rect x="191" y="122" width="12" height="12" rx="2" ' + ink("fill", NEW) + "/>", text("num", 210, 132, vi ? "nước mới" : "new water", "start"));
      // The line of times.
      out.push(line("axis", X, Y, X + WIDE, Y));
      MARKS.forEach(function (g) { x = px(log10(g[0])); out.push(line("axis", x, Y, x, Y + 6), text("num", x, Y + 22, vi ? g[2] : g[1])); });
      IONS.forEach(function (i, k) {
        x = px(-log10(i[2]));
        out.push('<circle cx="' + x.toFixed(1) + '" cy="' + Y + '" r="' + (k === v.ion - 1 ? 7 : 4) + '" ' + ink("fill", i[1] === 2 ? TWO : THREE) + ' fill-opacity="' + (k === v.ion - 1 ? 1 : 0.5) + '"/>');
      });
      // The name of the ion stays clear of the line of the chosen time.
      x = px(m.stay); y = px(v.t); a = Math.abs(x - y) < 20 ? (x < y ? y - 20 : y + 20) : x;
      out.push(line("axis", x, Y - 9, x, Y - 20), '<text x="' + a.toFixed(1) + '" y="' + (Y - 25) + '" text-anchor="middle" font-size="14" ' + ink("fill", hue) + ">" + name(ion) + "</text>");
      x = px(v.t);
      out.push('<line x1="' + x.toFixed(1) + '" y1="' + (Y - 58) + '" x2="' + x.toFixed(1) + '" y2="' + Y + '" stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", NEW) + "/>");
      out.push(text("num", Math.min(Math.max(x, 58), W - 58), Y - 65, vi ? "thời gian đã chọn" : "chosen time", "middle", " " + ink("fill", NEW)));
      out.push(text("num", X + WIDE, H - 10, vi ? "thời gian ở lại trung bình" : "mean stay", "end"));
      return out.join("");
    },
  };
})());
