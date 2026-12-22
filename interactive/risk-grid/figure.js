/* F2, chapter 1: a grid of how bad against how often. The reader moves one mark on it; all fields with the same product get a frame.
   See figure.yaml. The colour is that of figs/F2/_f2_01.py, mixed with the paper or the ink of the page. */
chbFigure("risk-grid", (function () {
  var W = 400, H = 262, HOT = "#B3471B", X0 = 122, Y0 = 212, CW = 50, CH = 38;
  var WORDS = {
    en: { often: ["in 1000 years", "in 100 years", "in ten years", "in a year", "in a week"], bad: ["plaster", "doctor", "hospital", "for life", "death"], top: "once", side: "how bad" },
    vi: { often: ["trong 1000 năm", "trong 100 năm", "trong mười năm", "trong một năm", "trong một tuần"], bad: ["băng dán", "bác sĩ", "bệnh viện", "suốt đời", "tử vong"], top: "một lần", side: "nặng đến đâu" },
  };

  function mix(kind, part, other) { return kind + ":color-mix(in srgb, " + HOT + " " + part + "%, " + other + ")"; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + anchor + '">' + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = v.bad * v.often;
      return { product: p, say: v.bad >= 4 ? "stop" : v.often >= 4 && v.bad <= 2 ? "habit" : p <= 4 ? "go" : "change" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], w = WORDS[t.lang] || WORDS.en, frames = [], b, o, x, y;
      for (o = 1; o <= 5; o++) {
        out.push(text("num", X0 - 7, Y0 - CH * (o - 0.5) + 4, w.often[o - 1], "end"));
        for (b = 1; b <= 5; b++) {
          x = X0 + CW * (b - 1);
          y = Y0 - CH * o;
          out.push('<rect x="' + x + '" y="' + y + '" width="' + (CW - 2) + '" height="' + (CH - 2) + '" stroke="none" style="' + mix("fill", 4 + 2.4 * b * o, "var(--paper, #ffffff)") + '"/>');
          if (b * o === m.product) frames.push('<rect x="' + (x + 1) + '" y="' + (y + 1) + '" width="' + (CW - 4) + '" height="' + (CH - 4) + '" fill="none" stroke-width="2.2" style="' + mix("stroke", 78, "var(--ink, #1a1a1a)") + '"/>');
          if (b !== v.bad || o !== v.often) out.push(text("num", x + CW / 2 - 1, y + CH / 2 + 4, t.num(b * o, 0), "middle"));
        }
      }
      for (b = 1; b <= 5; b++) out.push(text("num", X0 + CW * (b - 0.5) - 1, Y0 + 15, w.bad[b - 1], "middle"));
      out.push(text("lab", X0 - 7, 14, w.top, "end"), text("lab", X0 + 2.5 * CW, Y0 + 36, w.side, "middle"), frames.join(""));
      x = X0 + CW * (v.bad - 0.5) - 1;
      y = Y0 - CH * (v.often - 0.5) - 1;
      out.push('<circle cx="' + x + '" cy="' + y + '" r="14" style="' + mix("fill", 78, "var(--ink, #1a1a1a)") + '"/>');
      out.push('<text x="' + x + '" y="' + (y + 4.5) + '" text-anchor="middle" font-size="13" font-weight="bold" style="fill:var(--paper, #ffffff)">' + t.num(m.product, 0) + "</text>");
      return out.join("");
    },
  };
})());
