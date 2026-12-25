/* P5, chapter 8: the upper valley moves, and the weights of the bands follow. The still picture is figs/P5/p5-08-slide-the-valley.py. */
chbFigure("slide-the-valley", (function () {
  var W = 460, H = 300, MID = 230, S = 21, STEP = 7, UP = 112, LOW = 172, BASE = 268, UPPER = "#7E22CE", CLOUD = "#0F766E", LAST = 24;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra ? " " + extra : "") + ">" + s + "</text>";
  }
  function line(x1, y1, x2, y2, extra) {
    return "<line " + extra + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>';
  }
  function weights(d) {
    var m = d * d / 4, w = Math.exp(-m), out = [], k;
    for (k = 0; k <= LAST; k++) { out.push(w); w = w * m / (k + 1); }
    return out;
  }
  function bowl(centre, floor, from, to) {
    var out = [], i, a;
    for (i = 0; i <= 80; i++) { a = from + (to - from) * i / 80; out.push((centre + S * a).toFixed(2) + "," + (floor - STEP * a * a / 4).toFixed(2)); }
    return out.join(" ");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = weights(v.shift), size = Math.abs(v.shift);
      return { sum: w.reduce(function (a, b) { return a + b; }, 0), mean: v.shift * v.shift / 4, top: Math.max.apply(null, w),
        say: size === 0 ? "same" : size < 2 ? "small" : size === 2 ? "two" : "large" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", d = v.shift, w = weights(d), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var x0 = MID + S * d, land = UP - STEP * d * d / 4, cloud = [], i, a, k, side = d >= 0;
      function X(n) { return 40 + 16.2 * n; }
      out.push('<polyline class="line" fill="none" points="' + bowl(MID, LOW, -3.6, 3.6) + '"/>');
      for (i = 0; i <= 80; i++) { a = -3.8 + 7.6 * i / 80; cloud.push((MID + S * a).toFixed(2) + "," + (LOW - STEP / 2 - 26 * Math.exp(-a * a / 2)).toFixed(2)); }
      out.push('<polygon points="' + cloud.join(" ") + '" fill-opacity="0.35" stroke-width="1.4" ' + ink("fill", CLOUD) + ' stroke="' + CLOUD + '"/>');
      out.push('<polyline fill="none" stroke-width="2.2" ' + ink("stroke", UPPER) + ' points="' + bowl(x0, UP, Math.max(-6.4, -10 - d), Math.min(6.4, 10 - d)) + '"/>');
      out.push(line(MID, LOW - STEP / 2, MID, land, 'stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", UPPER)));
      out.push('<circle cx="' + MID + '" cy="' + land.toFixed(2) + '" r="4.5" ' + ink("fill", UPPER) + "/>");
      out.push(text("lab", side ? 8 : W - 8, 104, vi ? "thung lũng trên" : "upper valley", side ? "start" : "end", ink("fill", UPPER)));
      out.push(text("lab", side ? 8 : W - 8, 168, vi ? "thung lũng dưới" : "lower valley", side ? "start" : "end"));
      out.push(line(X(-0.7), BASE, X(LAST + 0.7), BASE, 'class="axis"'));
      for (k = 0; k <= LAST; k++) if (w[k] > 0.002) out.push('<rect x="' + (X(k) - 4.5).toFixed(1) + '" y="' + (BASE - 72 * w[k]).toFixed(2) + '" width="9" height="' + (72 * w[k]).toFixed(2) + '" ' + ink("fill", UPPER) + "/>");
      for (k = 0; k <= LAST; k += 5) out.push(text("num", X(k), BASE + 14, String(k)));
      out.push(text("lab", W - 12, 212, vi ? "trọng số của các dải" : "weights of the bands", "end"));
      out.push(text("lab", W - 12, 297, vi ? "số bậc v′ của trạng thái trên" : "step v′ of the upper state", "end"));
      return out.join("");
    },
  };
})());
