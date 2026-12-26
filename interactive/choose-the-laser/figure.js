/* A3, chapter 7: one line, one glow, four lasers; see figure.yaml. */
chbFigure("choose-the-laser", (function () {
  var W = 460, H = 280, X0 = 20, X1 = 440, NM = [532, 633, 785, 1064], HUE = ["#15803D", "#BE123C", "#7F1D1D", "#475569"], LINE = "#1D4ED8", GLOW = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, extra) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function curve(hex, wide, d, extra) { return '<path fill="none" stroke-width="' + wide + '" ' + ink("stroke", hex) + (extra || "") + ' d="' + d + '"/>'; }
  function box(x, y, w, h, hex, light) {
    return '<rect x="' + x.toFixed(2) + '" y="' + y.toFixed(2) + '" width="' + w.toFixed(2) + '" height="' + h.toFixed(2) + '" ' + ink("fill", hex) + ' fill-opacity="' + light + '"/>';
  }
  function path(f, x0, x1, n, t) {
    var d = "", k, p;
    for (k = 0; k <= n; k++) { p = f(x0 + (x1 - x0) * k / n); d += (k ? "L" : "M") + t.f2(p[0]) + " " + t.f2(p[1]); }
    return d;
  }
  function r4(x) { return Math.round(x * 1e4) / 1e4; }
  function size(nm) { return 10 * Math.pow(1064 / nm, 4); }
  function shine(nm, g) { return 1000 * g * Math.exp(-(nm - 532) / 60); }
  function over(nm, g) { return size(nm) / Math.sqrt(size(nm) + shine(nm, g)); }
  function dice(k) { var a = Math.sin(k * 12.9898 + 4.1) * 43758.5453, b = Math.sin(k * 78.233 + 1.7) * 24634.6345; a -= Math.floor(a); b -= Math.floor(b); return Math.sqrt(-2 * Math.log(a + 1e-6)) * Math.cos(2 * Math.PI * b); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var nm = NM[v.laser - 1], best = 0, k;
      for (k = 1; k < 4; k++) if (over(NM[k], v.glow) > over(NM[best], v.glow)) best = k;
      return { place: r4(1e7 / (1e7 / nm - 992)), line: r4(size(nm)), shine: r4(shine(nm, v.glow)), over: r4(over(nm, v.glow)), say: best === v.laser - 1 ? "best" : best > v.laser - 1 ? "glow" : "faint" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', nm = NM[v.laser - 1], hue = HUE[v.laser - 1], k, noise = 1 / m.over, d = "", x, y;
      function px(n) { return X0 + (X1 - X0) * (n - 450) / 800; }
      function bar(yy, n, hex, name) { return text(X0, yy + 4, name, "start") + box(X0 + 108, yy - 6, Math.max(1, 62 * Math.log(Math.max(n, 1)) / Math.LN10), 12, hex, 0.6); }
      out += line("axis", X0, 52, X1, 52);
      for (k = 500; k <= 1200; k += 100) out += line("tick", px(k), 52, px(k), 56) + text(px(k), 69, t.num(k, 0));
      out += line("", px(nm), 52, px(nm), 16, ' stroke-width="3" ' + ink("stroke", hue)) + line("", px(m.place), 52, px(m.place), 32, ' stroke-width="3" ' + ink("stroke", LINE));
      out += text(px(nm) - 6, 26, vi ? "laser" : "laser", "end") + text(px(m.place) + 6, 42, vi ? "vạch" : "line", "start") + text(X1, 12, "nm", "end");
      out += bar(92, m.line, LINE, vi ? "vạch" : "line") + bar(112, m.shine, GLOW, vi ? "ánh phát sáng" : "glow");
      out += line("grid", X0, 232, X1, 232);
      for (k = 0; k <= 210; k++) {
        x = X0 + 2 * k; y = Math.exp(-Math.pow((k - 105) / 4, 2)) + noise * dice(k + 1);
        d += (k ? "L" : "M") + t.f2(x) + " " + t.f2(Math.max(134, Math.min(262, 232 - 58 * y)));
      }
      return out + curve("#1F2328", 1.2, d) + text(X0 + 210, 275, vi ? "sau khi trừ ánh phát sáng" : "after the glow is taken off");
    },
  };
})());
