/* S15, chapter 1: equal numbers of two coins in two bags on two scales. The words are in figure.yaml. The still twin is
   figs/S15/s15-01-same-number-two-bags.py. */
chbFigure("same-number-two-bags", (function () {
  var W = 400, H = 224, SMALL = "#B45309", LARGE = "#1D4ED8", MARK = "#0F6868", PAN = 176, UNIT = 1.3;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, col) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (col ? " " + ink("fill", col) : "") + '>' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, tint) {
    return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="2" fill="' + hex + '" fill-opacity="' + tint + '" stroke-width="1" ' + ink("stroke", hex) + "/>";
  }
  function scale(x, y, w, words) {                            // a pocket scale, the middle of its pan at (x, y)
    return rect(x - w / 2 + 4, y, w - 8, 5, "#6B7280", 0.5) + rect(x - w / 2, y + 5, w, 30, "#6B7280", 0.18) +
      '<rect class="bg" x="' + (x - w / 2 + 10).toFixed(1) + '" y="' + (y + 9).toFixed(1) + '" width="' + (w - 20).toFixed(1) + '" height="22" rx="3"/>' + text("lab", x, y + 24.5, words);
  }
  function bag(x, w, hex, n, coin, high) {                    // a bag that you can look into, with n coins on each other
    var out = '<path d="M' + (x - w / 2) + " 22V" + PAN + "H" + (x + w / 2) + 'V22" fill="' + hex + '" fill-opacity="0.07" stroke-width="1.3" ' + ink("stroke", hex) + "/>", i;
    for (i = 0; i < n; i++) out += rect(x - coin / 2, PAN - 1 - (i + 1) * high, coin, high, hex, 0.35);
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 2 * v.coins, b = 5 * v.coins;
      return { small: a, large: b, difference: b - a, ratio: b / a, say: v.coins === 1 ? "one" : v.coins < 20 ? "more" : "full" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", base = PAN + 35;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(bag(62, 62, SMALL, v.coins, 34, 5.2) + scale(62, PAN, 88, t.num(m.small, 0) + " g"));
      out.push(bag(166, 62, LARGE, v.coins, 48, 7.2) + scale(166, PAN, 88, t.num(m.large, 0) + " g"));
      out.push(text("lab", 62, 14, vi ? "mỗi đồng 2 g" : "2 g each", "middle", SMALL) + text("lab", 166, 14, vi ? "mỗi đồng 5 g" : "5 g each", "middle", LARGE));
      // the two masses as bars, so that the difference is a piece of the right bar
      out.push(line("axis", 236, base, 392, base));
      out.push(rect(250, base - m.small * UNIT, 40, m.small * UNIT, SMALL, 0.3) + rect(306, base - m.large * UNIT, 40, m.large * UNIT, LARGE, 0.3));
      out.push('<line stroke-width="1" stroke-dasharray="4 3" ' + ink("stroke", MARK) + ' x1="250" y1="' + (base - m.small * UNIT).toFixed(1) + '" x2="358" y2="' + (base - m.small * UNIT).toFixed(1) + '"/>');
      out.push('<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="354" y1="' + (base - m.small * UNIT).toFixed(1) + '" x2="354" y2="' + (base - m.large * UNIT).toFixed(1) + '"/>');
      out.push(text("lab", 360, Math.min(base - (m.small + m.large) / 2 * UNIT + 4, base - 5), t.num(m.difference, 0) + " g", "start", MARK));
      out.push(text("lab", 314, 24, (vi ? "tỉ số " : "ratio ") + t.num(m.ratio, 1), "middle", MARK));
      return out.join("");
    },
  };
})());
