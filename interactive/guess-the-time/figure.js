/* Q2, chapter 2: the time of one energy, read off the lines through the measured times of the alkanes; see figure.yaml. */
chbFigure("guess-the-time", (function () {
  /* processor times in seconds for one to five carbon atoms: data/Q2/chain-times, times.csv */
  var NAMES = ["PBE", "HF", "B3LYP", "MP2", "CCSD(T)"], TIMES = [];
  var COLOUR = ["#166534", "#6B7280", "#1D4ED8", "#BE123C", "#BE123C"], W = 460, H = 290, X0 = 66, X1 = 440, Y0 = 236, Y1 = 26, LOW = -1, HIGH = 9;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) { return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>"; }
  function count(n) { return 24 * n + 10; }                 /* functions of a chain with n carbon atoms in def2-SVP: 14 for C, 5 for H */
  function power(j) {                                         /* the slope of the best line through the three longest chains */
    var x = [], y = [], n, a, b, s = 0, q = 0;
    for (n = 3; n <= 5; n += 1) { x.push(Math.log(count(n))); y.push(Math.log(TIMES[j][n - 1])); }
    a = (x[0] + x[1] + x[2]) / 3;
    b = (y[0] + y[1] + y[2]) / 3;
    for (n = 0; n < 3; n += 1) { s += (x[n] - a) * (y[n] - b); q += (x[n] - a) * (x[n] - a); }
    return { p: s / q, at: function (k) { return Math.exp(b + s / q * (Math.log(k) - a)); } };
  }
  function px(k) { return X0 + (X1 - X0) * Math.log(k / 30) / Math.log(1100 / 30); }
  function py(s) { return Y0 - (Y0 - Y1) * (Math.log(s) / Math.LN10 - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.carbon), j = Math.round(v.method) - 1, l = power(j), s = n <= 5 ? TIMES[j][n - 1] : l.at(count(n));
      return { functions: count(n), power: l.p, hours: s / 3600, say: n <= 5 ? "measured" : s < 3600 ? "hour" : s < 86400 ? "day" : s < 3.156e7 ? "year" : "never" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", j, n, l, me = Math.round(v.method) - 1, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', marks, s = m.hours * 3600;
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6);
      marks = vi ? [[1, "1 giây"], [60, "1 phút"], [3600, "1 giờ"], [86400, "1 ngày"], [3.156e7, "1 năm"]] : [[1, "1 s"], [60, "1 min"], [3600, "1 h"], [86400, "1 day"], [3.156e7, "1 year"]];
      for (n = 0; n < marks.length; n += 1) out += line("", X0 - 5, py(marks[n][0]), X1, py(marks[n][0]), ' stroke-width="0.6" stroke-opacity="0.45" ' + ink("stroke", "#6B7280")) + text("num", X0 - 8, py(marks[n][0]) + 4, marks[n][1], "end");
      for (n = 0; n < 4; n += 1) { l = [1, 6, 20, 40][n]; out += line("tick", px(count(l)), Y0, px(count(l)), Y0 + 5) + text("num", px(count(l)), Y0 + 19, String(l)); }
      out += text("num", (X0 + X1) / 2, 280, vi ? "số nguyên tử cacbon" : "number of carbon atoms") + text("num", 6, 13, vi ? "thời gian bộ xử lí" : "processor time", "start");
      for (j = 0; j < 5; j += 1) {
        l = power(j);
        out += line("", px(count(3)), py(l.at(count(3))), px(count(40)), py(l.at(count(40))), ' stroke-dasharray="5 4" stroke-width="' + (j === me ? 2.4 : 1) + '" stroke-opacity="' + (j === me ? 1 : 0.5) + '" ' + ink("stroke", COLOUR[j]));
        for (n = 1; n <= 5; n += 1) out += '<circle cx="' + px(count(n)).toFixed(1) + '" cy="' + py(TIMES[j][n - 1]).toFixed(1) + '" r="' + (j === me ? 3.6 : 2) + '" fill="var(--bg, #ffffff)" stroke-width="1.4" ' + ink("stroke", COLOUR[j]) + "/>";
      }
      out += '<circle cx="' + px(m.functions).toFixed(1) + '" cy="' + py(s).toFixed(1) + '" r="6" ' + ink("fill", COLOUR[me]) + "/>";
      out += text("num", X0 + 14, 34, NAMES[me] + "/def2-SVP", "start", " " + ink("fill", COLOUR[me]));
      return out;
    },
  };
})());
