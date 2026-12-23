/* P4, chapter 6: one step gets faster by 1 percent; see figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("one-percent-faster", (function () {

  var W = 460, H = 176, A = "#1D4ED8", HID = "#86198F", C = "#B45309", ON = "#0F6868", HOME = "#BE123C";
  var BACK = [1000, 0.01, 10, 30], NEXT = 10, LEFT = 40, FULL = 330;                 // 1/s, and the bar for 1 percent
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (hex ? " " + ink("fill", hex) : "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function dot(x, y, r, hex) { return '<circle r="' + r + '" ' + ink("fill", hex) + ' cx="' + x.toFixed(2) + '" cy="' + y.toFixed(2) + '"/>'; }
  function arrow(x0, x1, y, k, hex) {
    var s = x1 > x0 ? 1 : -1, w = Math.max(1, Math.min(7, 1 + 1.6 * (Math.log(k) / Math.LN10 + 1))), h = 4 + w;
    return line("", x0, y, x1 - 8 * s, y, ' stroke-width="' + w.toFixed(1) + '" ' + ink("stroke", hex)) +
      '<polygon ' + ink("fill", hex) + ' points="' + [[x1, y], [x1 - 11 * s, y - h], [x1 - 11 * s, y + h]].map(function (p) { return p.join(","); }).join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var back = BACK[v.m - 1], before = NEXT / (back + NEXT), after = v.s === 1 ? 1.01 * NEXT / (1.01 * back + NEXT) : 1.01 * NEXT / (back + 1.01 * NEXT);
      var gain = 100 * (after / before - 1);
      return { old: before, new: after, gain: gain, say: gain >= 0.9 ? "has" : gain < 0.1 ? "lost" : "part" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi", back = BACK[v.m - 1], x = v.s === 1 ? 44 : 220;
      out.push('<rect x="' + x + '" y="6" width="152" height="92" rx="6" fill="none" stroke-dasharray="5 3" stroke-width="1.4" ' + ink("stroke", ON) + "/>");
      out.push(text("lab", x + 76, 20, vi ? "nhanh hơn 1 %" : "1 % faster", "middle", ON));
      out.push(dot(26, 58, 10, A), '<polygon ' + ink("fill", HID) + ' points="208,44 222,58 208,72 194,58"/>', '<rect x="386" y="49" width="18" height="18" ' + ink("fill", C) + "/>");
      out.push(text("lab", 26, 88, "A"), text("lab", 208, 92, "B"), text("lab", 395, 88, "C"));
      out.push(arrow(52, 184, 50, 1, ON), arrow(184, 52, 68, back, HOME), arrow(232, 368, 58, NEXT, ON));
      out.push(text("num", 118, 40, "1", "middle", ON), text("num", 118, 88, t.num(back, back < 1 ? 2 : 0), "middle", HOME), text("num", 300, 44, t.num(NEXT, 0), "middle", ON));
      out.push('<rect x="' + LEFT + '" y="130" width="' + FULL + '" height="16" fill="none" stroke-width="1" ' + ink("stroke", "#6B7280") + "/>");
      out.push('<rect x="' + LEFT + '" y="130" width="' + t.f2(FULL * m.gain) + '" height="16" ' + ink("fill", HID) + "/>");
      [0, 0.5, 1].forEach(function (q) { out.push(text("num", LEFT + FULL * q, 162, t.num(q, q % 1 ? 1 : 0) + (q === 1 ? " %" : ""))); });
      out.push(text("lab", LEFT, 122, vi ? "cả phản ứng nhanh thêm" : "the whole gains", "start", HID));
      return out.join("");
    },
  };
})());
