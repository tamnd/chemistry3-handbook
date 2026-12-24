/* O2, chapter 3: the rate of two steps in a row, k f h/(a + h), with the free part f of the amine, h = 10^-pH and a = 10^-3. The same as free() and
   rate() in figs/O2/_o2_03.py. */
chbFigure("ph-of-an-imine", (function () {
  var W = 440, H = 220, CHANGE = 3, IN = "#1D4ED8", OUT = "#B45309";
  function free(ph, n) { return 1 / (1 + Math.pow(10, n - ph)); }
  function second(ph) { return 1 / (1 + Math.pow(10, ph - CHANGE)); }      /* h/(a + h), the time of the attack as a part of the whole */
  function rate(ph, n) { return free(ph, n) * second(ph); }
  function top(n) { return (n + CHANGE) / 2; }
  function X(ph) { return 36 + ph * 17.2; }
  function Y(r) { return 176 - 124 * r; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.number;
      return { free: 100 * free(v.ph, n), rate: 100 * rate(v.ph, n) / rate(top(n), n), top: top(n),
        say: Math.abs(v.ph - CHANGE) < 1e-9 ? "equal" : v.ph < CHANGE ? "attack" : "water" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.number, best = rate(top(n), n), d = "", k, r = rate(v.ph, n) / best, share = second(v.ph);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      for (k = 0; k <= 12; k += 2) out += '<line class="tick" x1="' + t.f2(X(k)) + '" x2="' + t.f2(X(k)) + '" y1="176" y2="180"/><text class="num" text-anchor="middle" x="' + t.f2(X(k)) + '" y="193">' + k + "</text>";
      [0, 1].forEach(function (y) { out += '<line class="tick" x1="32" x2="36" y1="' + Y(y) + '" y2="' + Y(y) + '"/><text class="num" text-anchor="end" x="28" y="' + (Y(y) + 4) + '">' + y + "</text>"; });
      out += '<path class="axis" d="M36 40V176H244"/>';
      for (k = 0; k <= 240; k++) d += (k ? "L" : "M") + t.f2(X(k / 20)) + " " + t.f2(Y(rate(k / 20, n) / best));
      out += '<path class="line" style="fill:none" d="' + d + '"/><line class="ref" x1="' + t.f2(X(v.ph)) + '" x2="' + t.f2(X(v.ph)) + '" y1="176" y2="' + t.f2(Y(r)) + '"/><circle class="dot" cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(r)) + '" r="5"/>';
      out += '<text class="lab" x="20" y="24">' + (vi ? "tốc độ, theo phần của đỉnh" : "rate, in parts of the top") + '</text><text class="lab" text-anchor="middle" x="140" y="212">pH</text>';
      out += '<text class="lab" x="262" y="24">pH ' + t.num(v.ph, 1) + ", " + (vi ? "chỉ số " : "number ") + t.num(n, 1) + '</text><text class="lab" x="262" y="62">' + (vi ? "phần thời gian" : "part of the time") + "</text>";
      [[104, share, IN, vi ? "amine tấn công" : "attack of the amine"], [156, 1 - share, OUT, vi ? "nước rời đi" : "water leaves"]].forEach(function (b) {
        out += '<text class="lab" x="262" y="' + (b[0] - 8) + '">' + b[3] + '</text><rect x="262" y="' + b[0] + '" width="124" height="12" style="fill:none;stroke:var(--ink-3, #6b6b6b);stroke-width:1"/>' +
          '<rect x="262" y="' + b[0] + '" width="' + t.f2(124 * b[1]) + '" height="12" style="fill:' + b[2] + '"/><text class="lab" x="392" y="' + (b[0] + 11) + '">' + t.num(100 * b[1], 0) + " %</text>";
      });
      return out;
    },
  };
})());
