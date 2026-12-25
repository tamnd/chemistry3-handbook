/* F2, chapter 10: three thin tubes of benzoic acid with 0, 2 and 10 % of strangers in one block. */
chbFigure("melting-range", (function () {
  var W = 400, H = 236, T0 = 395.52, HEAT = 18000, R = 8.314462618, ZERO = 273.15, LOW = 86.46810113064504, X = [0, 0.02, 0.10], MID = [170, 255, 340];

  function liquid(x, t) {
    if (x === 0) return t < T0 - ZERO ? 0 : 1;
    if (t < LOW) return 0;
    if (t >= T0 - ZERO) return 1;
    return Math.min(1, x / (1 - Math.exp(-HEAT / R * (1 / (t + ZERO) - 1 / T0))));
  }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function grain(x, y, k, r) {
    var a = 1.7 * k, p = [];
    for (var i = 0; i < 5; i++) p.push((x + r * (1.1 + 0.25 * Math.sin(3 * k + i)) * Math.cos(a + 1.2566 * i)).toFixed(1) + "," + (y + r * Math.sin(a + 1.2566 * i)).toFixed(1));
    return '<polygon class="line fill-soft" points="' + p.join(" ") + '"/>';
  }
  function tube(x, share) {
    var out = [], foot = 178, k, i, rows = 11, n;
    if (share > 0.2) {
      var top = foot - 58 * share;
      out.push('<path class="fill-a" d="M' + (x - 16) + " " + top.toFixed(1) + "V" + (foot - 14) + "a16 14 0 0 0 32 0V" + top.toFixed(1) + 'Z"/>');
    }
    n = share >= 1 ? 0 : Math.max(1, Math.round((1 - share) * 44));
    if (n <= 4) for (k = 0; k < n; k++) out.push(grain(x - 6 + 5 * k, foot - 7 - 3 * (k % 2), k + 2, 4));
    else for (k = 0; k < n; k++) {
      i = Math.floor(k / 4);
      out.push(grain(x + (share > 0.45 ? 5.4 : 7.4) * (k % 4 - 1.5), foot - 8 - 8.8 * i * (1 - 0.25 * Math.min(1, share / 0.8)), k, 4));
    }
    if (share >= 0.2 && share < 0.45) for (i = 0; i < (n / 4 - 2) * 0.7; i++) out.push('<circle class="fill-a" r="3" cx="' + (x + (i % 2 ? 12.5 : -12.5)) + '" cy="' + (foot - 18 - 11 * i) + '"/>');
    out.push('<path class="line" fill="none" d="M' + (x - 16) + " 40V" + (foot - 14) + "a16 14 0 0 0 32 0V40" + '"/>');
    return out.join("");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = X.map(function (x) { return liquid(x, v.t); });
      return { a: 100 * (1 - s[0]), b: 100 * (1 - s[1]), c: 100 * (1 - s[2]),
        say: s[0] === 1 ? "clear" : s[1] === 1 ? "first" : s[2] === 1 ? "second" : s[2] > 0 ? "third" : "dry" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", y = 178 - 130 * (v.t - 75) / 55, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect class="line" fill="none" x="52" y="34" width="12" height="146" rx="6"/>', '<circle class="fill-ink" cx="58" cy="184" r="11"/>');
      out.push('<rect class="fill-ink" x="56" y="' + t.f2(y) + '" width="4" height="' + t.f2(184 - y) + '"/>', text("num", 72, t.f2(y + 4), t.num(v.t, 1) + " °C", "start"));
      [m.a, m.b, m.c].forEach(function (left, i) {
        out.push(tube(MID[i], 1 - left / 100), text("num", MID[i], 200, t.num(100 * X[i], 0) + " %"));
      });
      out.push(text("lab", 255, 220, vi ? "phần của chất lạ" : "share of strangers"));
      return out.join("");
    },
  };
})());
