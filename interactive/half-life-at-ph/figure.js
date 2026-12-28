/* O2, chapter 5: the half-lives of ethyl acetate and of acetamide in water at 25 °C, at a pH that the reader chooses. Three constants for each (Mabey and Mill
   1978, Tables 5.6 and 5.8): with acid, with water, with hydroxide. The still twin is figs/O2/o2-05-half-life-at-ph.py. */
chbFigure("half-life-at-ph", (function () {
  var W = 460, H = 220, X0 = 112, X1 = 440, YEAR = 365.25 * 86400, BLUE = "#1D4ED8", BROWN = "#B45309";
  var ESTER = [1.1e-4, 1.5e-10, 0.11], AMIDE = [8.36e-6, 0, 4.71e-5];
  var MARKS = [[60, "1 minute", "1 phút"], [3600, "1 hour", "1 giờ"], [86400, "1 day", "1 ngày"], [YEAR, "1 year", "1 năm"], [100 * YEAR, "100 years", "100 năm"],
    [1e4 * YEAR, "10,000 years", "10\u202f000 năm"], [1e6 * YEAR, "1 million years", "1 triệu năm"]];
  var UNITS = [[YEAR, "years", "năm"], [86400, "days", "ngày"], [3600, "hours", "giờ"], [60, "minutes", "phút"], [1, "seconds", "giây"]];
  function f1(q) { return q.toFixed(1); }
  function ink(kind, hex) { return 'style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, hex, at) {
    return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (at || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function half(k, ph) { return Math.LN2 / (k[0] * Math.pow(10, -ph) + k[1] + k[2] * Math.pow(10, ph - 14)); }
  function px(s) {
    var a = Math.log10(60), b = Math.log10(1e6 * YEAR), q = (Math.log10(s) - a) / (b - a);
    return X0 + (X1 - X0) * Math.max(0, Math.min(1, q));
  }
  function said(s, t) {
    var u = UNITS.filter(function (r) { return s >= r[0]; })[0] || UNITS[4], q = s / u[0], p;
    if (q >= 100) { p = Math.pow(10, Math.floor(Math.log10(q)) - 2); return t.num(Math.round(q / p) * p, 0) + " " + u[t.lang === "vi" ? 2 : 1]; }
    return t.num(q, q < 10 ? 1 : 0) + " " + u[t.lang === "vi" ? 2 : 1];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var e = half(ESTER, v.ph), a = half(AMIDE, v.ph);
      return { ester: e / YEAR, amide: a / YEAR, times: a / e, say: a < 80 * YEAR ? "life" : v.ph < 5.5 ? "acid" : v.ph > 8 ? "base" : "rest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push(text(X0 - 10, 28, "pH " + t.num(v.ph, 1), null, "end"));
      out.push('<line class="axis" stroke-width="3" x1="' + X0 + '" y1="24" x2="' + X1 + '" y2="24"/>');
      [0, 7, 14].forEach(function (n) { out.push(text(X0 + (X1 - X0) * n / 14, 46, t.num(n, 0))); });
      out.push('<circle r="7" cx="' + f1(X0 + (X1 - X0) * v.ph / 14) + '" cy="24" ' + ink("fill", "#0F766E") + "/>");
      MARKS.forEach(function (r, i) {
        out.push('<line class="axis" stroke-width="0.6" x1="' + f1(px(r[0])) + '" y1="62" x2="' + f1(px(r[0])) + '" y2="176"/>');
        out.push(text(px(r[0]) + (i === 6 ? 10 : 0), i % 2 ? 210 : 192, r[vi ? 2 : 1], null, i === 6 ? "end" : "middle"));
      });
      [["ethyl acetate", m.ester * YEAR, 88, BLUE], ["acetamide", m.amide * YEAR, 144, BROWN]].forEach(function (r) {
        var x = px(r[1]), left = x > 330;
        out.push(text(X0 - 10, r[2] + 5, r[0], r[3], "end"));
        out.push('<rect x="' + X0 + '" y="' + (r[2] - 11) + '" width="' + f1(Math.max(x - X0, 2)) + '" height="22" fill-opacity="0.35" stroke-width="1.4" style="fill:' + r[3] + ";stroke:" + r[3] + '"/>');
        out.push(text(x + (left ? -8 : 8), r[2] + 5, said(r[1], t), left ? null : r[3], left ? "end" : "start"));
      });
      return out.join("");
    },
  };
})());
