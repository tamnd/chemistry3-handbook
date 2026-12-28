/* P10, chapter 11: seven pieces of the splits and their activities against time, both scales with equal factors. Half-lives in seconds, yields for one split. */
chbFigure("who-counts-when", (function () {
  var W = 440, H = 300, L = 58, R = 428, TOP = 30, FOOT = 250, DAY = 86400, YEAR = 365.25 * DAY, FAR = 6.5, LOW = -2, HIGH = 5.6;
  var SEVEN = [
    ["mo", "Mo-99", 237326.4, 0.061318, "#7C3AED"],
    ["i", "I-131", 693377.28, 0.028784, "#BE123C"],
    ["ba", "Ba-140", 1101686.4, 0.063142, "#1D4ED8"],
    ["zr", "Zr-95", 5532364.8, 0.065018, "#0F766E"],
    ["ce", "Ce-144", 24616224, 0.054744, "#6B7280"],
    ["cs", "Cs-137", 949252608, 0.062208, "#C2410C"],
    ["sr", "Sr-90", 912330216, 0.05729, "#A16207"]];
  var MARKS = [[3600, "1 hour", "1 giờ"], [DAY, "1 day", "1 ngày"], [30 * DAY, "1 month", "1 tháng"], [YEAR, "1 year", "1 năm"], [10 * YEAR, "10 years", "10 năm"], [100 * YEAR, "100 years", "100 năm"]];

  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function px(p) { return L + (R - L) * p / FAR; }
  function py(q) { return FOOT - (FOOT - TOP) * (q - LOW) / (HIGH - LOW); }
  function activity(s, p) { var lam = Math.log(2) / s[2]; return 1e12 * s[3] * lam * Math.exp(-lam * 3600 * Math.pow(10, p)); }
  function leader(p) {
    var best = 0, k;
    for (k = 1; k < 7; k++) { if (activity(SEVEN[k], p) > activity(SEVEN[best], p)) { best = k; } }
    return best;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = SEVEN[leader(v.power)];
      return { days: Math.pow(10, v.power) / 24, top: activity(s, v.power), mean: s[2] / Math.log(2) / DAY, say: s[0] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], first = leader(v.power), k, x = t.f2(px(v.power));
      for (k = -2; k <= 5; k++) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(py(k)) + '" x2="' + R + '" y2="' + t.f2(py(k)) + '"/><text class="num" x="' + (L - 6) + '" y="' + t.f2(py(k) + 4) + '" text-anchor="end">' + (vi ? ["0,01", "0,1", "1", "10", "100", "1.000", "10.000", "100.000"] : ["0.01", "0.1", "1", "10", "100", "1,000", "10,000", "100,000"])[k + 2] + "</text>");
      }
      MARKS.forEach(function (q) {
        var u = t.f2(px(Math.log(q[0] / 3600) / Math.LN10));
        out.push('<line class="grid" x1="' + u + '" y1="' + TOP + '" x2="' + u + '" y2="' + FOOT + '"/><text class="num" x="' + u + '" y="' + (FOOT + 16) + '" text-anchor="middle">' + q[vi ? 2 : 1] + "</text>");
      });
      SEVEN.forEach(function (s, n) {
        var d = "", p, q, a;
        for (p = 0; p <= FAR + 1e-9; p += 0.05) {
          a = activity(s, p);
          q = a > 0 ? Math.log(a) / Math.LN10 : -99;
          if (q < LOW) { break; }
          d += (d ? "L" : "M") + t.f2(px(p)) + " " + t.f2(py(q));
        }
        out.push('<path fill="none" d="' + d + '" stroke-width="' + (n === first ? 3.4 : 1.4) + '" style="' + ink("stroke", s[4]) + (n === first ? "" : ";stroke-opacity:0.6") + '"/>');
        if (n !== 5) { out.push('<text class="num" x="' + t.f2(px(p) - (n === 6 ? 3 : 0)) + '" y="' + (FOOT - (n % 2 ? 16 : 5)) + '" text-anchor="' + (n === 6 ? "end" : "start") + '" style="' + ink("fill", s[4]) + '">' + (n === 6 ? "Cs, Sr" : s[1].split("-")[0]) + "</text>"); }
        a = activity(s, v.power);
        if (Math.log(a) / Math.LN10 >= LOW) { out.push('<circle r="' + (n === first ? 5 : 2.8) + '" cx="' + x + '" cy="' + t.f2(py(Math.log(a) / Math.LN10)) + '" style="' + ink("fill", s[4]) + '"/>'); }
      });
      out.push('<line class="muted" x1="' + x + '" y1="' + TOP + '" x2="' + x + '" y2="' + FOOT + '"/>');
      out.push('<text class="lab" x="424" y="46" text-anchor="end" style="' + ink("fill", SEVEN[first][4]) + '">' + (vi ? "dẫn đầu: " : "leader: ") + SEVEN[first][1] + "</text>");
      out.push('<path class="axis" fill="none" d="M' + L + " " + TOP + "V" + FOOT + "H" + R + '"/>');
      out.push('<text class="lab" x="8" y="17" text-anchor="start">' + (vi ? "hoạt độ, Bq, cho một triệu triệu lần phân hạch" : "activity in Bq for a million million splits") + "</text>");
      out.push('<text class="lab" x="' + (L + R) / 2 + '" y="' + (FOOT + 37) + '" text-anchor="middle">' + (vi ? "thời gian sau các lần phân hạch" : "time after the splits") + "</text>");
      return out.join("");
    },
  };
})());
