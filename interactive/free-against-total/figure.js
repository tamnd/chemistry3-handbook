/* I2, chapter 10: how much ammonia stays free when nickel is in the water, and the shares that follow. Data to read. See figure.yaml. */
chbFigure("free-against-total", (function () {
  var W = 460, H = 290, X = 48, Y = 236, WIDE = 226, HIGH = 190, MOST = 0.2;
  var INK = ["#64748B", "#0E7490", "#15803D", "#A16207", "#C2410C", "#BE123C", "#7C3AED"], LOGS = [2.795, 2.24, 1.73, 1.19, 0.75, 0.03];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"/>'; }
  function shares(free) {
    var e = [1], n, all;
    for (n = 0; n < 6; n++) e.push(e[n] * Math.pow(10, LOGS[n]) * free);
    all = e.reduce(function (s, a) { return s + a; }, 0);
    return e.map(function (a) { return a / all; });
  }
  function mean(free) { return shares(free).reduce(function (s, a, n) { return s + n * a; }, 0); }
  function solve(metal, all) {                                               // halving: the sum of free and held grows with what is free
    var low = 0, high = all, i, mid;
    for (i = 0; i < 80; i++) { mid = (low + high) / 2; if (mid + metal * mean(mid) > all) high = mid; else low = mid; }
    return (low + high) / 2;
  }
  function px(a) { return X + WIDE * a / MOST; }
  function py(a) { return Y - HIGH * a / MOST; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var free = solve(v.metal, v.all), part = free / v.all;
      return { free: free, held: 100 * (1 - part), mean: mean(free), say: part > 0.9 ? "plenty" : part > 0.5 ? "half" : "little" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "M" + px(0) + " " + py(0), i, a, s = shares(m.free);
      [0, 0.05, 0.1, 0.15, 0.2].forEach(function (g) {
        out.push(line("grid", X, py(g), X + WIDE, py(g)), text("num", X - 6, py(g) + 4, g ? t.num(g, 2) : "0", "end"), text("num", px(g), Y + 18, g ? t.num(g, 2) : "0"));
      });
      out.push(line("axis", X, Y, X + WIDE, Y), line("axis", X, Y, X, py(MOST)), line("grid", px(0), py(0), px(MOST), py(MOST)));
      out.push(text("num", 10, 22, vi ? "tự do (mol/L)" : "free (mol/L)", "start"), text("num", X + WIDE, H - 10, vi ? "toàn bộ ammonia (mol/L)" : "all ammonia (mol/L)", "end"));
      for (i = 1; i <= 50; i++) { a = MOST * i / 50; d += "L" + px(a).toFixed(1) + " " + py(solve(v.metal, a)).toFixed(1); }
      out.push('<path d="' + d + '" fill="none" stroke-width="2.4" ' + ink("stroke", "#0F6868") + "/>");
      out.push('<line x1="' + px(v.all).toFixed(1) + '" y1="' + py(v.all).toFixed(1) + '" x2="' + px(v.all).toFixed(1) + '" y2="' + py(m.free).toFixed(1) + '" stroke-width="2" stroke-dasharray="4 3" ' + ink("stroke", "#1D4ED8") + "/>");
      out.push('<circle cx="' + px(v.all).toFixed(1) + '" cy="' + py(m.free).toFixed(1) + '" r="5" ' + ink("fill", "#B45309") + "/>");
      out.push(text("num", W - 12, 22, vi ? "phần trăm số ion" : "percent of the ions", "end"));
      s.forEach(function (p, n) {
        var y = 44 + 28 * n;
        out.push(text("lab", 306, y + 12, String(n), "end", ' font-weight="bold" ' + ink("fill", INK[n])));
        out.push('<rect x="312" y="' + y + '" width="' + (100 * p).toFixed(2) + '" height="16" fill="' + INK[n] + '" fill-opacity="0.35" stroke-width="1.2" ' + ink("stroke", INK[n]) + "/>");
        out.push(text("num", W - 12, y + 13, t.num(100 * p, 0), "end"));
      });
      return out.join("");
    },
  };
})());
