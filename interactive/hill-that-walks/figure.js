/* A3, chapter 8: a crowd in a row of cups after n steps, and the same crowd as a spot on a strip. See figure.yaml. */
chbFigure("hill-that-walks", (function () {
  var W = 460, H = 262, X0 = 30, X1 = 440, Y0 = 150, TOP = 42, BLUE = "#1D4ED8", WATER = "#0E7490";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function shares(n, p) {
    var out = [], k, s = 0, j;
    for (k = 0; k <= n; k++) { out.push(s); s += Math.log(n - k) - Math.log(k + 1); }
    for (j = 0; j <= n; j++) out[j] = Math.exp(out[j] + j * Math.log(p) + (n - j) * Math.log(1 - p));
    return out;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = Math.sqrt(v.steps * v.share * (1 - v.share));
      return { mean: v.steps * v.share, width: s, part: s / v.steps, say: v.steps <= 5 ? "few" : v.steps < 50 ? "some" : "many" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.steps, q = shares(n, v.share), high = Math.max.apply(null, q), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      var one = (X1 - X0) / 101, best = q.indexOf(high), a, b, k;
      function px(k) { return X0 + (k + 0.5) * one; }
      q.forEach(function (s, k) { var h = (Y0 - TOP) * s / high; if (h > 0.3) out.push('<rect x="' + t.f2(px(k) - 0.42 * one) + '" width="' + t.f2(0.84 * one) + '" y="' + t.f2(Y0 - h) + '" height="' + t.f2(h) + '" ' + ink("fill", BLUE) + "/>"); });
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 0; k <= 100; k += 20) out.push('<line class="axis" x1="' + t.f2(px(k)) + '" x2="' + t.f2(px(k)) + '" y1="' + Y0 + '" y2="' + (Y0 + 4) + '"/>', text("num", px(k), Y0 + 17, String(k)));
      out.push('<line stroke-width="1.6" stroke-dasharray="5 3" x1="' + t.f2(px(n)) + '" x2="' + t.f2(px(n)) + '" y1="' + TOP + '" y2="' + Y0 + '" ' + ink("stroke", WATER) + "/>");
      out.push(text("num", Math.min(px(n), vi ? 414 : 426), TOP - 6, vi ? "mép trước" : "front"));
      out.push(text("lab", 12, 16, (vi ? "cốc đầy nhất: số " + best + ", " : "fullest cup: number " + best + ", ") + t.num(100 * high, 0) + " %", "start"), text("lab", X1, Y0 + 34, vi ? "số của cốc" : "number of the cup", "end"));
      a = px(0); b = px(100);
      out.push('<rect x="' + t.f2(a - 8) + '" width="' + t.f2(b - a + 12) + '" y="206" height="28" fill="#FFFFFF" fill-opacity="0.9"/><rect x="' + t.f2(a - 8) + '" width="' + t.f2(b - a + 8) + '" y="206" height="28" fill="' + WATER + '" fill-opacity="0.15"/>');
      q.forEach(function (s, k) {
        var w = (b - a) / n, x0 = Math.max(a - 8, a + (k - 0.5) * w), x1 = Math.min(b + 4, a + (k + 0.5) * w);
        if (s / high > 0.01) out.push('<rect x="' + t.f2(x0) + '" width="' + t.f2(x1 - x0) + '" y="209" height="22" fill="' + BLUE + '" fill-opacity="' + (0.9 * s / high).toFixed(3) + '"/>');
      });
      out.push('<rect stroke-width="1.2" fill="none" stroke="#6B7280" x="' + t.f2(a - 8) + '" width="' + t.f2(b - a + 12) + '" y="206" height="28"/>');
      out.push(text("lab", 12, 200, vi ? "vẫn đám đông ấy trên dải giấy" : "the same crowd on a strip", "start"), text("num", a, 250, vi ? "xuất phát" : "start"), text("num", b, 250, vi ? "mép trước" : "front", "end"));
      return out.join("");
    },
  };
})());
