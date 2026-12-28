/* M2, chapter 11: a row of hills that a field tilts, with the hops along the field and against it. The tilt of the picture grows with the field, but it is drawn
   six times too large beside a hill of 0.80 eV. The still twin is m2-11-tilted-hills in figs/M2/m2-11-current.py. */
chbFigure("tilted-hills", (function () {
  var W = 440, H = 300, E0 = 1.602176634e-19, K0 = 1.380649e-23, STEP = 398.8e-12, LINE = "#0F6868", ALONG = "#C2410C", BACK = "#1E6091";
  function mix(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = E0 * v.field * 1e6 * STEP / (2 * K0 * v.t);
      return { along: 1000 * Math.exp(2 * u), net: 100 * Math.tanh(u), drop: 1000 * v.field * 1e6 * STEP, say: v.field === 0 ? "flat" : u < 0.1 ? "line" : "strong" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', p = [], x, tilt = 0.25 * v.field, D = 126, X0 = 30;
      function curve(x) { return 178 - 41 * (1 - Math.cos(2 * Math.PI * (x - X0 - 64) / D)) + tilt * (x - X0 - 190) / D; }
      function word(x, y, s, a) { return '<text class="lab" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
      function hook(x0, x1, y, width, hex) {
        var s = x1 > x0 ? 1 : -1;
        return '<path d="M' + x0 + "," + y + " Q" + (x0 + x1) / 2 + "," + (y - 34) + " " + (x1 - 4 * s) + "," + (y - 5) + '" style="fill:none;stroke-width:' + f1(width) + ";" + mix("stroke", hex) + '"/><polygon points="' + x1 + "," + y + " " + (x1 - 13 * s) + "," + (y - 3) + " " + (x1 - 4 * s) + "," + (y - 14) + '" style="' + mix("fill", hex) + '"/>';
      }
      for (x = X0; x <= X0 + 380; x += 3) p.push(x + "," + f1(curve(x)));
      out += '<polyline points="' + p.join(" ") + '" style="fill:none;stroke-width:2.8;' + mix("stroke", LINE) + '"/>';
      out += '<circle cx="' + (X0 + 190) + '" cy="' + f1(curve(X0 + 190) - 9) + '" r="9" style="' + mix("fill", ALONG) + '"/>';
      out += hook(X0 + 200, X0 + 300, 72, Math.min(7, 2 + 1.2 * Math.log(m.along / 1000)), ALONG) + hook(X0 + 180, X0 + 80, 72, 2, BACK);
      out += word(X0 + 260, 34, (vi ? "xuôi: " : "along: ") + t.num(m.along, 0)) + word(X0 + 116, 34, vi ? "ngược: 1000" : "against: 1000");
      out += word(W / 2, H - 14, vi ? "độ nghiêng được vẽ quá lớn" : "the tilt is drawn too large");
      return out;
    }
  };
})());
