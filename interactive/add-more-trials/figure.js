/* F5, chapter 10: the scatter of an answer falls with the root of the number of trials. The reader adds points, sees where the run stands on
   the curve, and sees the answer with its band on a line. The counts are those of the dice with the seed 10; see figure.yaml. The still
   twin is figs/F5/f5-10-add-more-trials.py. */
chbFigure("add-more-trials", (function () {
  var W = 460, H = 300, X0 = 52, X1 = 444, Y0 = 172, Y1 = 34, LINE = "#1D4ED8", BAND = "#B45309";
  var SPREAD = 4 * Math.sqrt(Math.PI / 4 * (1 - Math.PI / 4));
  var INSIDE = [80, 157, 236, 315, 393, 470, 549, 629, 709, 787, 868, 951, 1029, 1114, 1191, 1268, 1347, 1427, 1507, 1589, 1671, 1750, 1827, 1905,
    1985, 2072, 2157, 2230, 2301, 2381, 2457, 2540];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function px(n) { return X0 + (X1 - X0) * n / 3200; }
  function py(u) { return Y0 - (Y0 - Y1) * u / 0.24; }
  function pi(a) { return X0 + (X1 - X0) * (a - 2.9) / 0.6; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var answer = 4 * INSIDE[Math.round(v.n / 100) - 1] / v.n, u = SPREAD / Math.sqrt(v.n), away = Math.abs(answer - Math.PI) / u;
      return { answer: answer, u: u, away: away, say: v.n < 400 ? "few" : away <= 1 ? "in" : "out" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", pts = [], n, y = 240;
      [0, 0.05, 0.1, 0.15, 0.2].forEach(function (u) {
        out.push('<line class="ref" x1="' + X0 + '" x2="' + X1 + '" y1="' + py(u).toFixed(1) + '" y2="' + py(u).toFixed(1) + '"/>');
        out.push(text("num", X0 - 6, py(u) + 4, t.num(u, 2), "end"));
      });
      for (n = 50; n <= 3200; n += n < 400 ? 10 : 50) pts.push(px(n).toFixed(1) + "," + py(SPREAD / Math.sqrt(n)).toFixed(1));
      out.push('<polyline fill="none" stroke-width="2.4" ' + ink("stroke", LINE) + ' points="' + pts.join(" ") + '"/>');
      [0, 800, 1600, 2400, 3200].forEach(function (k) { out.push(text("num", px(k), Y0 + 17, k)); });
      out.push(text("lab", 8, 18, vi ? "độ phân tán theo số điểm" : "scatter against the number of points", "start"));
      out.push('<line class="tick" stroke-dasharray="3 3" x1="' + px(v.n).toFixed(1) + '" x2="' + px(v.n).toFixed(1) + '" y1="' + py(m.u).toFixed(1) + '" y2="' + Y0 + '"/>');
      out.push("<circle " + ink("fill", LINE) + ' cx="' + px(v.n).toFixed(1) + '" cy="' + py(m.u).toFixed(1) + '" r="6"/>');
      out.push('<rect fill-opacity="0.3" ' + ink("fill", BAND) + ' x="' + pi(m.answer - m.u).toFixed(1) + '" y="' + (y - 13) + '" width="' + (pi(m.answer + m.u) - pi(m.answer - m.u)).toFixed(1) + '" height="26"/>');
      out.push('<line class="tick" x1="' + X0 + '" x2="' + X1 + '" y1="' + y + '" y2="' + y + '"/>');
      [2.9, 3, 3.1, 3.2, 3.3, 3.4, 3.5].forEach(function (a) {
        out.push('<line class="tick" x1="' + pi(a).toFixed(1) + '" x2="' + pi(a).toFixed(1) + '" y1="' + y + '" y2="' + (y + 5) + '"/>');
        out.push(text("num", pi(a), y + 29, t.num(a, 1)));
      });
      out.push("<circle " + ink("fill", BAND) + ' cx="' + pi(m.answer).toFixed(1) + '" cy="' + y + '" r="5"/>');
      out.push('<line stroke-width="2" ' + ink("stroke", LINE) + ' x1="' + pi(Math.PI).toFixed(1) + '" x2="' + pi(Math.PI).toFixed(1) + '" y1="' + (y - 18) + '" y2="' + (y + 12) + '"/>');
      out.push(text("lab", pi(Math.PI), y - 23, "π"));
      out.push(text("lab", 230, H - 8, vi ? "chấm và dải: kết quả với độ phân tán" : "dot and band: the answer with its scatter"));
      return out.join("");
    },
  };
})());
