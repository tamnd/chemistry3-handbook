/* E1, chapter 13: four bars on an axis that begins at 86, or lower, down to 0. See figure.yaml. */
chbFigure("where-the-axis-begins", (function () {
  var W = 360, H = 236, FLOOR = 200, HIGH = 160, TOP = 94, OCHRE = "#B45309", GREY = "#5A6470";
  var BARS = [["A", 88], ["B", 90], ["C", 91], ["ours", 93]];
  var WORDS = { en: ["“My teeth feel clean”, percent of 100 people each", "ours"], vi: ["“Răng tôi thấy sạch”, phần trăm của 100 người mỗi loại", "của chúng tôi"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { drawn: (93 - v.start) / (88 - v.start), number: 93 / 88, say: v.start === 86 ? "cut" : v.start === 0 ? "whole" : "between" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], span = TOP - v.start, k, x, y, hex, p;
      var step = span <= 10 ? 2 : span <= 25 ? 5 : span <= 50 ? 10 : 20;
      function up(p) { return FLOOR - HIGH * (p - v.start) / span; }
      out.push('<text class="lab" x="40" y="18">' + (WORDS[t.lang] || WORDS.en)[0] + "</text>");
      for (p = v.start; p <= TOP; p += step) {
        y = up(p);
        out.push('<line x1="40" x2="350" y1="' + y + '" y2="' + y + '" stroke-width="' + (p > v.start ? 0.5 : 1.6) + '" style="' + ink("stroke", GREY) + '"/>');
        out.push('<text class="lab" x="34" y="' + (y + 4) + '" text-anchor="end">' + p + "</text>");
      }
      for (k = 0; k < 4; k++) {
        x = 58 + 74 * k; y = up(BARS[k][1]); hex = k === 3 ? OCHRE : GREY;
        out.push('<rect x="' + x + '" y="' + y + '" width="46" height="' + (FLOOR - y) + '" stroke-width="1.4" style="' + ink("fill", hex, 50) + ";" + ink("stroke", hex) + '"/>');
        out.push('<rect class="bg" x="' + (x + 12) + '" y="' + (y - 16) + '" width="22" height="14"/>');
        out.push('<text class="lab" x="' + (x + 23) + '" y="' + (y - 5) + '" text-anchor="middle">' + BARS[k][1] + "</text>");
        out.push('<text class="lab" x="' + (x + 23) + '" y="' + (FLOOR + 18) + '" text-anchor="middle">' + (k === 3 ? (WORDS[t.lang] || WORDS.en)[1] : BARS[k][0]) + "</text>");
      }
      return out.join("");
    },
  };
})());
