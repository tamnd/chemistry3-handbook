/* A3, chapter 3: from the scatter of the blank and the slope of the calibration line to the limits; see figure.yaml. */
chbFigure("limit-machine", (function () {
  var W = 460, H = 270, X0 = 46, X1 = 440, Y0 = 222, Y1 = 34, LOW = 34, HIGH = 58, BLANK = 40, Z = 1.6448536269515, BLUE = "#1D4ED8", ORANGE = "#C2410C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function py(y) { return Y0 - (Y0 - Y1) * (y - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var limit = 2 * Z * v.scatter / v.slope;
      return { line: Z * v.scatter / v.slope, limit: limit, full: 10 * v.scatter / v.slope, say: limit < 5 ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', top = m.limit < 1.7 ? 2 : m.limit < 4.3 ? 5 : m.limit < 8.6 ? 10 : 20, k, end = Math.min(top, (HIGH - BLANK) / v.slope);
      function px(x) { return X0 + (X1 - X0) * x / top; }
      function way(x, hex, dash) {
        var y = BLANK + v.slope * x, extra = ' fill="none" stroke-width="2.2"' + (dash ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", hex);
        return "<path" + extra + ' d="M' + t.f2(X0) + " " + t.f2(py(y)) + "L" + t.f2(px(x)) + " " + t.f2(py(y)) + "L" + t.f2(px(x)) + " " + t.f2(Y0) + '"/><circle r="4" ' + ink("fill", hex) + ' cx="' + t.f2(px(x)) + '" cy="' + t.f2(Y0) + '"/>';
      }
      out += '<rect fill-opacity="0.22" ' + ink("fill", GREY) + ' x="' + X0 + '" width="' + (X1 - X0) + '" y="' + t.f2(py(BLANK + v.scatter)) + '" height="' + t.f2(py(BLANK - v.scatter) - py(BLANK + v.scatter)) + '"/>';
      for (k = 36; k <= 56; k += 4) out += line("tick", X0 - 4, py(k), X0, py(k)) + text("num", X0 - 7, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 5; k += 1) out += line("tick", px(top * k / 5), Y0, px(top * k / 5), Y0 + 4) + text("num", px(top * k / 5), Y0 + 17, t.num(top * k / 5, top === 2 ? 1 : 0));
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1);
      out += line("ink", px(0), py(BLANK), px(end), py(BLANK + v.slope * end), ' stroke="currentColor" stroke-width="2.4"');
      out += way(m.line, ORANGE, true) + way(m.limit, BLUE, false);
      out += text("num", X0, 18, vi ? "số đọc, số đếm" : "reading, counts", "start") + text("num", X1, 18, vi ? "dải xám: độ tản của mẫu trắng" : "grey band: scatter of the blank", "end");
      return out + text("num", X0, 262, vi ? "cam: vạch; xanh: giới hạn phát hiện" : "orange: line; blue: detection limit", "start") + text("num", X1, 262, "µg/L", "end");
    },
  };
})());
