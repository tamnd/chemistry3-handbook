/* P9, chapter 10: hits by helium take the spare energy of an excited molecule away; see figure.yaml. The still picture is figs/P9/p9-10-pictures.py (calm). */
chbFigure("a-gas-that-calms", (function () {
  var W = 420, H = 230, BLUE = "#6D28D9", RED = "#BE123C", GREY = "#6B7280", HEAT = "#B45309";
  var ATOMS = [[38, 52], [92, 30], [150, 66], [214, 34], [252, 78]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, x, y, hex, w) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke-width:' + w + ";" + ink("stroke", hex) + '"/>'; }
  function ball(x, y, r, hex, full) {
    return '<circle class="bg" cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '"/><circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" style="fill-opacity:' + full + ";stroke-width:1.2;" + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>';
  }
  function text(x, y, s, a) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.round(v.hits);
      return { spare: n > 3 ? -352 : 44 - 15 * n, say: n === 0 ? "rich" : n < 3 ? "less" : n === 3 ? "poor" : "rest" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.round(v.hits), hex = n > 3 ? GREY : BLUE, x = 120, y = 158, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      ATOMS.forEach(function (p, i) { out.push(ball(p[0] + (i * 37 + n * 23) % 30 - 12, p[1] + (i * 29 + n * 17) % 22 - 10, 5, GREY, 0.1)); });
      // the molecule shakes less and less
      var s = Math.max(4 - n, 0) * 2, k;
      for (k = 1; k <= s / 2; k += 1) out.push('<path d="M' + (x - 58 - 5 * k) + " " + (y + 4) + " q -4 12 0 24 M" + (x + 58 + 5 * k) + " " + (y + 4) + ' q 4 12 0 24" style="fill:none;stroke-width:1.2;' + ink("stroke", BLUE) + '"/>');
      out.push(line(x, y, x - 38, y + 20, GREY, 2), line(x, y, x + 38, y + 20, GREY, 2), line(x - 3, y, x - 3, y - 42, GREY, 2), line(x + 3, y, x + 3, y - 42, GREY, 2));
      out.push(ball(x - 38, y + 20, 13, hex, 0.45), ball(x + 38, y + 20, 13, hex, 0.45), ball(x, y, 13, hex, 0.45), ball(x, y - 42, 13, RED, 0.45));
      // the helium atom that has just taken energy
      if (n > 0) {
        out.push(ball(x + 62, y - 22, 5, HEAT, 0.5), '<path d="M' + (x + 68) + " " + (y - 30) + ' q 9 -2 7 -11 q 9 -2 7 -11 q 9 -2 7 -11" style="fill:none;stroke-width:2;' + ink("stroke", HEAT) + '"/>');
      }
      // the bar: the price of the bond is the line
      out.push(line(300, 150, 406, 150, GREY, 1.6));
      if (m.spare > 0) out.push('<rect x="335" y="' + (150 - 2.4 * m.spare).toFixed(1) + '" width="36" height="' + (2.4 * m.spare).toFixed(1) + '" style="fill-opacity:.55;' + ink("fill", BLUE) + '"/>');
      out.push(text(353, 168, vi ? "giá của liên kết" : "the price of the bond"));
      out.push(text(353, 24, vi ? "phần dư" : "to spare"));
      out.push(text(x, 214, n > 2 ? (vi ? "còn nguyên vẹn" : "stays whole") : (vi ? "bị kích thích" : "excited")));
      return out.join("");
    },
  };
})());
