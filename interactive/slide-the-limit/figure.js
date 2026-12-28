/* E3, chapter 13: the intake for each kilogram of the body on a scale with steps of ten, with the limit and the dose without an effect; see figure.yaml. */
chbFigure("slide-the-limit", (function () {
  var W = 460, H = 236, X0 = 40, X1 = 425, Y = 172, LIMIT = 40, NONE = 4000, GREEN = "#15803D", RED = "#B91C1C", BLUE = "#0369A1", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function px(a) { return X0 + (X1 - X0) * (Math.log(a) / Math.LN10 + 1) / 5; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var intake = v.conc * 0.25 * v.glasses / v.mass;
      return { intake: intake, share: 100 * intake / LIMIT, say: intake > LIMIT + 1e-9 ? "over" : "under" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(m.intake), left, hue = m.say === "over" ? RED : GREEN;
      out += '<rect x="' + X0 + '" y="146" width="' + t.f2(px(LIMIT) - X0) + '" height="26" fill="' + GREEN + '" fill-opacity="0.12"/>';
      out += line("axis", X0, Y, X1, Y);
      for (k = -1; k <= 4; k += 1) out += line("tick", px(Math.pow(10, k)), Y, px(Math.pow(10, k)), Y + 5) + text("num", px(Math.pow(10, k)), Y + 20, t.num(Math.pow(10, k), k < 0 ? 1 : 0));
      out += text("num", (X0 + X1) / 2, 224, vi ? "mg cho mỗi kg cơ thể, mỗi ngày" : "mg for each kg of the body, in a day");
      out += line("", px(LIMIT), 62, px(LIMIT), Y, ' stroke-width="2" ' + ink("stroke", BLUE)) + text("num", px(LIMIT), 38, vi ? "giới hạn" : "limit") + text("num", px(LIMIT), 54, t.num(LIMIT, 0));
      out += line("", px(NONE), 62, px(NONE), Y, ' stroke-width="2" stroke-dasharray="5 4" ' + ink("stroke", GREY)) + text("num", px(NONE) + 24, 38, vi ? "không thấy tác động" : "no effect found", "end") + text("num", px(NONE), 54, t.num(NONE, 0));
      out += line("", px(LIMIT) + 4, 78, px(NONE) - 4, 78, ' stroke-width="1.2" ' + ink("stroke", GREY)) + text("num", (px(LIMIT) + px(NONE)) / 2, 94, "× 100");
      out += line("", x, 126, x, Y - 8, ' stroke-width="3" ' + ink("stroke", hue)) + '<path ' + ink("fill", hue) + ' d="M' + t.f2(x) + " " + Y + "l-6 -11h12z" + '"/>';
      left = x > X0 + 90 && m.say === "under";
      out += text("num", left ? x - 7 : x + 7, 134, vi ? "lượng ăn vào" : "intake", left ? "end" : "start");
      return out;
    },
  };
})());
