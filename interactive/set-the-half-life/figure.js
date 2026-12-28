/* E2, chapter 11: what is left in the blood after the source is shut; see figure.yaml. */
chbFigure("set-the-half-life", (function () {
  var W = 460, H = 270, X0 = 52, X1 = 440, Y0 = 220, Y1 = 34, RED = "#BE123C", GREY = "#6B7280", TEAL = "#0F6868";
  var KNOWN = [["PFOA", 2.7], ["PFOS", 3.4], ["PFHxS", 5.3]];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function left(t, half) { return 100 * Math.pow(0.5, t / half); }
  function px(t) { return X0 + (X1 - X0) * t / 30; }
  function py(p) { return Y0 - (Y0 - Y1) * p / 100; }
  function curve(half, hex, t, extra) {
    var d = "", k;
    for (k = 0; k <= 30; k += 0.25) d += (d ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(left(k, half)));
    return '<path fill="none" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var share = left(v.time, v.half);
      return { share: share, passed: v.time / v.half, say: v.time === 0 ? "start" : share > 50 ? "more" : share > 5 ? "less" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(v.time), y = py(m.share);
      for (k = 0; k <= 100; k += 25) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 5, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 30; k += 5) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      for (k = 0; k < 3; k++) out += curve(KNOWN[k][1], GREY, t, ' stroke-width="1" stroke-dasharray="4 3"');
      out += curve(v.half, RED, t, ' stroke-width="2.4"');
      for (k = v.half; k <= 30.001; k += v.half) out += line("", px(k), Y0, px(k), Y0 - 9, ' stroke-width="2" ' + ink("stroke", TEAL));   // one mark for each half-life
      out += line("", x, Y0, x, y, ' stroke-width="1" ' + ink("stroke", RED)) + line("", X0, y, x, y, ' stroke-width="1" ' + ink("stroke", RED));
      out += '<circle r="4.5" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>';
      out += text("num", X1, 52, vi ? "nét đứt, từ trái sang: PFOA, PFOS, PFHxS" : "dashed, from the left: PFOA, PFOS, PFHxS", "end");
      return out + text("num", X0, 20, vi ? "phần trăm còn lại" : "percent left", "start") + text("num", X1, 258, vi ? "số năm sau khi nguồn bị đóng" : "years after the source was shut", "end");
    },
  };
})());
