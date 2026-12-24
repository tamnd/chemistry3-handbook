/* P4, chapter 4: one step or only a sum? See figure.yaml. The colours are those of the volume (figs/P4/_p4.py). */
chbFigure("step-judge", (function () {

  var W = 460, H = 216, YES = "#0F6868", NO = "#BE123C", GREY = "#6B7280";
  // the text of the line, the numbers on both sides, can it be a step, the reason
  var LINES = [
    ["H + Br\u2082 \u2192 HBr + Br", [1, 1], [1, 1], 1, "two partners meet", "hai hạt gặp nhau"],
    ["2 H\u2082 + O\u2082 \u2192 2 H\u2082O", [2, 1], [2], 0, "three would meet, and three bonds would break", "ba hạt phải gặp nhau, ba liên kết phải đứt"],
    ["H\u2082 + I\u2082 \u2192 2 HI", [1, 1], [2], 1, "two partners meet", "hai hạt gặp nhau"],
    ["O\u2083 \u2192 O\u2082 + O", [1], [1, 1], 1, "one molecule breaks", "một phân tử vỡ ra"],
    ["4 NH\u2083 + 5 O\u2082 \u2192 4 NO + 6 H\u2082O", [4, 5], [4, 6], 0, "nine would have to meet", "chín hạt phải gặp nhau"],
    ["NO + O\u2083 \u2192 NO\u2082 + O\u2082", [1, 1], [1, 1], 1, "two partners meet", "hai hạt gặp nhau"],
    ["2 N\u2082O\u2085 \u2192 4 NO\u2082 + O\u2082", [2], [4, 1], 0, "five pieces would leave at once", "năm mảnh phải bay ra cùng một lúc"],
    ["2 Br + M \u2192 Br\u2082 + M", [2, 1], [1, 1], 1, "three meet, and M takes the energy away", "ba hạt gặp nhau, và M mang năng lượng đi"],
  ];
  function sum(a) { return a.reduce(function (s, n) { return s + n; }, 0); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, extra) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="middle"' + (extra || "") + ">" + s + "</text>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = LINES[v.line - 1], can = l[3] === 1, say = "ask";
      if (v.guess > 0) say = ((v.guess === 1) === can ? "right" : "wrong") + (can ? "-step" : "-sum");
      return { before: sum(l[1]), after: sum(l[2]), can: can, say: say };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", l = LINES[v.line - 1], open = v.guess === 0, hex = open ? GREY : m.can ? YES : NO;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect x="60" y="24" width="340" height="58" rx="8" fill-opacity="' + (open ? 0 : 0.08) + '" stroke-width="' + (open || !m.can ? 0.9 : 1.8) + '"' + (open || !m.can ? ' stroke-dasharray="4 4"' : "") + ' fill="' + hex + '" ' + ink("stroke", hex) + "/>");
      out.push(text(230, 59, l[0], ' font-size="17"'));
      // one dot for each particle, a gap between two kinds; the arrow stands in the middle
      function row(list, right) {
        var step = 18, gap = 12, w = sum(list) * step + (list.length - 1) * gap, x = right ? 262 : 198 - w, j, k;
        for (j = 0; j < list.length; j++) {
          for (k = 0; k < list[j]; k++) {
            out.push('<circle cx="' + (x + step / 2) + '" cy="116" r="6.5" fill-opacity="' + (j ? 0.15 : 0.6) + '" stroke-width="1.2" fill="' + GREY + '" ' + ink("stroke", GREY) + "/>");
            x += step;
          }
          x += gap;
        }
      }
      row(l[1], false);
      row(l[2], true);
      out.push('<line class="axis" x1="212" y1="116" x2="244" y2="116"/><path class="axis" fill="none" d="M238 111 L245 116 L238 121"/>');
      out.push(text(230, 162, open ? (vi ? "một giai đoạn, hay chỉ là tổng?" : "one step, or only a sum?") : m.can ? (vi ? "có thể là một giai đoạn" : "can be a step") : (vi ? "chỉ là tổng" : "only a sum"), ' font-weight="600" ' + ink("fill", hex)));
      if (!open) out.push(text(230, 186, l[vi ? 5 : 4]));
      return out.join("");
    },
  };
})());
