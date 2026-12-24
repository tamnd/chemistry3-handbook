/* E2, chapter 1: two tubs on a stair after the tap was shut; see figure.yaml. */
chbFigure("two-tubs", (function () {
  var W = 460, H = 250, X0 = 230, X1 = 440, Y0 = 206, Y1 = 34, RED = "#BE123C", TEAL = "#0F6868", BLUE = "#0369A1", GREY = "#6B7280", DARK = "#1F2328";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function upper(t) { return 100 * Math.exp(-t); }
  function lower(t) { return 100 * (Math.exp(-t / 10) - 0.1 * Math.exp(-t)) / 0.9; }
  function px(t) { return X0 + (X1 - X0) * t / 30; }
  function py(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function tub(x, y, share, hole) {                                                                                 // 76 wide, 56 high, full at 48
    var h = 48 * share / 100, m = x + 38;
    return '<rect x="' + x + '" y="' + (y - h).toFixed(2) + '" width="76" height="' + h.toFixed(2) + '" fill="' + BLUE + '" fill-opacity="0.35"/>' + line("", x - 4, y - 48, x + 80, y - 48, ' stroke-dasharray="4 3" ' + ink("stroke", GREY)) +
      '<path fill="none" stroke-width="2" ' + ink("stroke", DARK) + ' d="M' + x + " " + (y - 56) + "V" + y + "H" + (m - hole) + "M" + (m + hole) + " " + y + "H" + (x + 76) + "V" + (y - 56) + '"/>';
  }
  function curve(f, hex, t, extra) {
    var d = "", k;
    for (k = 0; k <= 30; k += 0.25) d += (d ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(f(k)));
    return '<path fill="none" stroke-width="2" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { upper: upper(v.time), lower: lower(v.time), say: v.time === 0 ? "start" : v.time < 3 ? "first" : "waits" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(v.time);
      out += tub(14, 96, m.upper, 8) + tub(108, 188, m.lower, 2);
      if (m.upper > 0.5) out += line("", 52, 100, 52, 112, ' stroke-width="' + (0.6 + m.upper / 18).toFixed(2) + '" ' + ink("stroke", BLUE)) + '<path fill="none" stroke-width="' + (0.6 + m.upper / 18).toFixed(2) + '" ' + ink("stroke", BLUE) + ' d="M52 112H146V128"/>';
      out += line("", 146, 191, 146, 212, ' stroke-width="' + (0.6 + m.lower / 40).toFixed(2) + '" ' + ink("stroke", BLUE));
      out += text("num", 14, 32, vi ? "lưu 1 ngày" : "stays 1 day", "start") + text("num", 184, 232, vi ? "lưu 10 ngày" : "stays 10 days", "end");
      for (k = 0; k <= 100; k += 25) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 5, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 30; k += 10) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      out += line("", x, Y0, x, Y1, ' stroke-width="1" ' + ink("stroke", GREY)) + curve(upper, RED, t) + curve(lower, TEAL, t, ' stroke-dasharray="7 3"');
      out += '<circle r="4.5" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(py(m.upper)) + '"/><circle r="4.5" ' + ink("fill", TEAL) + ' cx="' + t.f2(x) + '" cy="' + t.f2(py(m.lower)) + '"/>';
      out += text("num", px(13), py(39), vi ? "bồn dưới" : "lower tub", "start") + text("num", px(4), py(8), vi ? "bồn trên" : "upper tub", "start");
      return out + text("num", X0, 20, vi ? "phần trăm" : "percent", "start") + text("num", X1, 242, vi ? "ngày" : "days", "end");
    },
  };
})());
