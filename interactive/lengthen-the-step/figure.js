/* F5, chapter 8: a push on B at 40 s that steps from the beginning multiply by 1 - 3393 h each time. The still twin is figs/F5/f5-08-storm.py. */
chbFigure("lengthen-the-step", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 440, Y0 = 36, Y1 = 216, SPEED = 3393;
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.h * 1e-4, z = SPEED * h;
      return { z: z, f: 1 - z, n: 40 / h, say: z <= 1 ? "calm" : z < 2 ? "rings" : "storm" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, x, y, d = "", dots = "", p = 1, last;
      var hue = m.say === "storm" ? "#BE123C" : "#1D4ED8", ink = "color-mix(in srgb, " + hue + " 78%, var(--ink, #1a1a1a))";
      function px(k) { return X0 + (X1 - X0) * k / 12.4; }
      function py(s) { return Y1 - (Y1 - Y0) * (s + 2.2) / 4.4; }
      function text(a, b, s, at) { return '<text x="' + a + '" y="' + b + '" font-size="13" text-anchor="' + (at || "start") + '" fill="currentColor">' + s + "</text>"; }
      out += '<path d="M' + X0 + " " + (Y0 - 10) + "V" + Y1 + "H" + (X1 + 8) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>';
      out += '<path d="M' + X0 + " " + py(0) + "H" + X1 + '" stroke="currentColor" stroke-dasharray="5 4" opacity="0.6"/>';
      for (i = 0; i <= 12; i += 2) out += '<path d="M' + px(i).toFixed(1) + " " + Y1 + 'v5" stroke="currentColor"/>' + text(px(i).toFixed(1), Y1 + 19, i, "middle");
      for (i = -2; i <= 2; i++) out += text(X0 - 9, (py(i) + 4).toFixed(1), (i < 0 ? "\u2212" : "") + Math.abs(i), "end");
      for (i = 0; i <= 12; i++) {
        x = px(i); y = py(p);
        if (Math.abs(p) > 2.2) {                       /* the line ends at the edge of the picture */
          last = p / m.f;
          x = px(i - 1 + ((p > 0 ? 2.2 : -2.2) - last) / (p - last));
          d += "L" + x.toFixed(1) + " " + py(p > 0 ? 2.2 : -2.2).toFixed(1);
          break;
        }
        d += (i ? "L" : "M") + x.toFixed(1) + " " + y.toFixed(1);
        dots += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="4" style="fill:' + ink + '"/>';
        p *= m.f;
      }
      out += '<path d="' + d + '" fill="none" stroke-width="2.4" style="stroke:' + ink + '"/>' + dots;
      return out + text(X0 + 8, 18, vi ? "phần còn lại của cú đẩy" : "push that is left") + text((X0 + X1) / 2, 256, vi ? "số thứ tự của bước" : "number of the step", "middle");
    },
  };
})());
