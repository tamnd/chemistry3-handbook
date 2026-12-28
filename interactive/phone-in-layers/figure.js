/* M3, chapter 1: a phone as seven layers that slide apart. See figure.yaml. */
chbFigure("phone-in-layers", (function () {
  var W = 440, H = 300, LINE = "#374151";
  var NAMES = ["glass", "film", "screen", "frame", "board", "cell", "back"];
  var FILLS = ["#DCE8F5", "#F9DFC0", "#C7D2FE", "#9CA3AF", "#BBF7D0", "#E5E7EB", "#D1FAE5"];
  var EN = ["cover glass", "film that feels a finger", "screen with its lights", "frame", "board with chips", "cell, speaker, motor", "back"];
  var VI = ["kính mặt trước", "màng cảm nhận ngón tay", "màn hình và đèn", "khung máy", "bo mạch và chip", "pin, loa, bộ rung", "mặt lưng"];
  /* A point of a layer: a from 0 to 1 along the phone, b from 0 to 1 across it. */
  function at(a, b, y) { return [22 + 150 * a + 62 * b, y - 46 * b]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = 8 + 6 * v.gap;
      return { height: h, times: h / 8, say: NAMES[v.part - 1] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], k, y, chosen, step = 4 + 1.45 * v.gap, top = 172 - 3 * step;
      function patch(a0, b0, a1, b1, h, fill, line) {
        return '<path d="M' + [at(a0, b0, h), at(a1, b0, h), at(a1, b1, h), at(a0, b1, h)].map(function (p) { return t.f2(p[0]) + " " + t.f2(p[1]); }).join("L") + 'Z" fill="' + fill + '" stroke="' + (line || "none") + '" stroke-width="0.8"/>';
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      for (k = 6; k >= 0; k--) {
        y = top + k * step;
        chosen = v.part === k + 1;
        out.push('<path d="M22 ' + t.f2(y) + "H172L234 " + t.f2(y - 46) + "v4L172 " + t.f2(y + 4) + "H22Z\" fill=\"" + LINE + '" fill-opacity="0.55" stroke="' + LINE + '" stroke-width="0.8"/>');
        out.push('<path d="M22 ' + t.f2(y) + "H172L234 " + t.f2(y - 46) + 'H84Z" fill="' + FILLS[k] + '" stroke="' + (chosen ? "#B91C1C" : LINE) + '" stroke-width="' + (chosen ? 2.4 : 1) + '"/>');
        if (k === 1) for (var i = 1; i < 8; i++) out.push('<line x1="' + t.f2(at(i / 8, 0, y)[0]) + '" y1="' + t.f2(y) + '" x2="' + t.f2(at(i / 8, 1, y)[0]) + '" y2="' + t.f2(y - 46) + '" stroke="#B45309" stroke-width="0.8"/>');
        if (k === 2) for (var a = 0; a < 6; a++) for (var b = 0; b < 3; b++) out.push(patch(0.06 + 0.15 * a, 0.1 + 0.28 * b, 0.16 + 0.15 * a, 0.3 + 0.28 * b, y, "#4F46E5"));
        if (k === 3) out.push(patch(0.06, 0.1, 0.94, 0.9, y, "#F9FAFB", LINE));
        if (k === 4) out.push(patch(0.1, 0.45, 0.35, 0.85, y, "#111827"), patch(0.45, 0.25, 0.7, 0.75, y, "#111827"), patch(0.1, 0.12, 0.16, 0.26, y, "#D97706"), patch(0.2, 0.12, 0.26, 0.26, y, "#D97706"), patch(0.78, 0.3, 0.9, 0.55, y, "#D97706"));
        if (k === 5) out.push(patch(0.06, 0.12, 0.62, 0.88, y, "#6B7280"), patch(0.7, 0.55, 0.92, 0.88, y, "#7C5C3E"), patch(0.7, 0.12, 0.92, 0.4, y, "#111827"));
      }
      for (k = 0; k < 7; k++) {
        chosen = v.part === k + 1;
        if (chosen) out.push('<rect x="250" y="' + (31 + 36 * k) + '" width="184" height="26" rx="5" fill="#B91C1C" fill-opacity="0.12" stroke="#B91C1C"/>');
        out.push('<text class="lab" x="258" y="' + (49 + 36 * k) + '">' + (k + 1) + "  " + (vi ? VI : EN)[k] + "</text>");
      }
      return out.join("");
    },
  };
})());
