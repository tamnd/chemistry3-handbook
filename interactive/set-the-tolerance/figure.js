/* F5, chapter 2: five answers for the molar mass of blue vitriol, 249.677 g/mol, on a line of shares, and a tolerance that the reader
   moves. The masses are those of elements.yaml. The still twin is figs/F5/f5-02-near.py. */
chbFigure("set-the-tolerance", (function () {
  var W = 480, H = 236, WANT = 249.677, X0 = 190, X1 = 460, Y0 = 48, Y1 = 192, GOOD = "#0F6B63", BAD = "#B91C3C", CHOSEN = "#1D4ED8";
  var other = 0;
  [[63.546, 1], [32.06, 1], [15.999, 9], [1.008, 10]].forEach(function (p) { for (var i = 0; i < p[1]; i++) other += p[0]; });
  var LIST = [[other, 1, "the same sum, other order", "cùng tổng, thứ tự khác"], [249.68, 1, "a label: 249.68", "ghi trên nhãn: 249,68"], [249.767, 0, "two digits turned: 249.767", "đổi chỗ hai chữ số: 249,767"],
    [WANT - 1.008, 0, "one H lost: 248.669", "mất một H: 248,669"], [WANT - 18.015, 0, "one water lost: 231.662", "mất một nước: 231,662"]];

  function share(p) { return Math.abs(p[0] - WANT) / WANT; }
  function near(p, e) { return share(p) <= Math.pow(10, e); }
  function x(e) { return X0 + (X1 - X0) * (e + 16) / 15; }
  function ink(c, prop) { return ' style="' + prop + ":color-mix(in srgb, " + c + ' 76%, var(--ink, #1a1a1a))"'; }
  function power(e) { return "10<tspan font-size=\"9\" dy=\"-5\">−" + (-e) + "</tspan>"; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var good = LIST.filter(function (p) { return p[1] && near(p, v.e); }).length, bad = LIST.filter(function (p) { return !p[1] && near(p, v.e); }).length;
      return { good: good, bad: bad, say: good < 2 ? "narrow" : bad ? "wide" : "right" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", at = x(v.e), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect x="' + X0 + '" y="' + Y0 + '" width="' + (at - X0).toFixed(1) + '" height="' + (Y1 - Y0) + '" fill="' + GOOD + '" fill-opacity="0.14"/>');
      out.push('<path d="M' + X0 + " " + Y0 + "V" + Y1 + "H" + (X1 + 10) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      for (var e = -16; e <= -1; e += 3) out.push('<path d="M' + x(e) + " " + Y1 + 'v5" stroke="currentColor" stroke-width="1"/><text x="' + x(e) + '" y="' + (Y1 + 19) + '" font-size="12" text-anchor="middle" fill="currentColor">' + power(e) + "</text>");
      out.push('<text x="' + ((X0 + X1) / 2) + '" y="230" font-size="12" text-anchor="middle" fill="currentColor">' + (vi ? "khoảng cách, tính bằng phần của số cần có" : "distance as a share of the wanted number") + "</text>");
      LIST.forEach(function (p, k) {
        var y = Y0 + 18 + 27 * k, a = x(Math.max(Math.log(share(p)) / Math.LN10, -15.6)), ok = near(p, v.e);
        out.push('<text x="4" y="' + (y + 4) + '" font-size="12" fill="currentColor">' + p[vi ? 3 : 2] + "</text>");
        out.push('<path d="' + (ok ? "M" + (a - 6) + " " + y + "l4 5l8 -11" : "M" + (a - 5) + " " + (y - 5) + "l10 10m0 -10l-10 10") + '" fill="none" stroke-width="2.6"' + ink(ok ? GOOD : BAD, "stroke") + "/>");
      });
      out.push('<path d="M' + at.toFixed(1) + " " + (Y0 - 8) + "V" + Y1 + '" stroke-width="3"' + ink(CHOSEN, "stroke") + "/>");
      out.push('<text x="' + Math.min(Math.max(at, X0 + 30), X1 - 40).toFixed(1) + '" y="20" font-size="12" text-anchor="middle"' + ink(CHOSEN, "fill") + ">" + (vi ? "dung sai: " : "tolerance: ") + power(v.e) + "</text>");
      return out.join("");
    },
  };
})());
