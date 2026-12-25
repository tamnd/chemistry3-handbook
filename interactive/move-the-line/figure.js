/* A3, chapter 3: a line between the hill of the blanks and the hill of a weak sample, and the two mistakes; see figure.yaml. */
chbFigure("move-the-line", (function () {
  var W = 460, H = 270, X0 = 20, X1 = 440, Y0 = 212, Y1 = 58, LOW = 33, HIGH = 59, BLANK = 40, ONE = 2, SLOPE = 4, BLUE = "#1D4ED8", ORANGE = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  /* The share of a bell that lies more than z standard deviations above its middle: a series near the middle, a continued fraction far out. */
  function above(z) {
    var x = Math.abs(z), k, s, term;
    if (x < 3) {
      for (k = 1, s = x, term = x; k < 80; k += 1) { term *= x * x / (2 * k + 1); s += term; }
      s = 0.5 - s * Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI);
    } else {
      for (k = 80, s = x; k > 0; k -= 1) s = x + k / s;
      s = Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI) / s;
    }
    return z < 0 ? 1 - s : s;
  }
  function px(y) { return X0 + (X1 - X0) * (y - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = ONE / Math.sqrt(v.n), alarm = 100 * above((v.line - BLANK) / s), miss = 100 * above((BLANK + SLOPE * v.amount - v.line) / s);
      return { alarm: alarm, miss: miss, say: alarm > 5 ? (miss > 5 ? "both" : "alarms") : miss > 5 ? "misses" : "good" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s = ONE / Math.sqrt(v.n), mean = BLANK + SLOPE * v.amount, at = px(v.line), x;
      function py(y, middle) { return Y0 - (Y0 - Y1) * Math.exp(-Math.pow((y - middle) / s, 2) / 2); }
      function hill(middle, hex, dash) {
        var d = "", k, y;
        for (k = 0; k <= 160; k += 1) { y = Math.max(LOW, Math.min(HIGH, middle + (k / 20 - 4) * s)); d += (k ? "L" : "M") + t.f2(px(y)) + " " + t.f2(py(y, middle)); }
        return '<path fill="none" stroke-width="2.2"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex) + ' d="' + d + '"/>';
      }
      function count(x) { return LOW + (x - X0) / (X1 - X0) * (HIGH - LOW); }
      for (x = X0 + 1.5; x < X1; x += 3) {
        if (x > at && py(count(x), BLANK) < Y0 - 0.6) out += line("", x, Y0, x, py(count(x), BLANK), ' stroke-width="1.3" ' + ink("stroke", ORANGE));
        if (x < at && py(count(x), mean) < Y0 - 0.6) out += line("", x, Y0, x, py(count(x), mean), ' stroke-width="1.8" stroke-dasharray="1.8 3.4" ' + ink("stroke", BLUE));
      }
      out += hill(BLANK, GREY, true) + hill(mean, BLUE, false) + line("axis", X0, Y0, X1, Y0);
      for (x = 34; x <= 58; x += 4) out += line("tick", px(x), Y0, px(x), Y0 + 4) + text("num", px(x), Y0 + 17, t.num(x, 0));
      out += line("ink", at, 50, at, Y0, ' stroke="currentColor" stroke-width="2.6"');
      out += text("num", px(BLANK) - 4, 42, vi ? "mẫu trắng" : "blank", "end") + text("num", px(mean) + 6, 42, t.num(v.amount, 1) + " µg/L", "start");
      out += text("num", Math.max(60, Math.min(400, at)), 18, (vi ? "vạch, " : "line, ") + t.num(v.line, 1));
      return out + text("num", X0, 262, vi ? "cam: báo động giả; chấm xanh: bỏ sót" : "orange: false alarms; blue dots: missed", "start") + text("num", X1, 262, vi ? "số đếm" : "counts", "end");
    },
  };
})());
