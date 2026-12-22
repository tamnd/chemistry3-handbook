/* F3, chapter 7: the digits of a mean, each as dark as the chance that it stands. The mean and the standard deviation are those of
   four weighings of Rayleigh (data/F3/rayleigh-1894); the number of weighings N changes only the uncertainty s/sqrt(N). */
chbFigure("digits-in-grey", (function () {
  var W = 400, H = 150, M = 2.3000775, S = 0.0018192, DIGITS = "2.3000775", MARK = "#B3471B";

  // The share of the bell between a and b standard deviations, by the rule of Simpson.
  function bell(a, b) {
    var lo = Math.max(a, -9), hi = Math.min(b, 9), n = 400, h = (hi - lo) / n, sum = 0, i, z;
    if (hi <= lo) return 0;
    for (i = 0; i <= n; i++) {
      z = lo + i * h;
      sum += (i === 0 || i === n ? 1 : i % 2 ? 4 : 2) * Math.exp(-z * z / 2);
    }
    return sum * h / 3 / Math.sqrt(2 * Math.PI);
  }
  // The chance that the true value and the mean are equal when both are rounded to k decimals.
  function chance(k, u) {
    var d = Math.pow(10, -k), r = Math.round(M / d) * d;
    return bell((r - d / 2 - M) / u, (r + d / 2 - M) / u);
  }
  function text(c, x, y, s, anchor, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (more || "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = S / Math.sqrt(v.n), third = 100 * chance(3, u);
      return { u: u, third: third, fourth: 100 * chance(4, u), say: third < 95 ? "few" : "third" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 26, i, k, p, q;
      for (i = 0; i < DIGITS.length; i++) {
        k = i - 1;                                  // the place after the decimal mark
        if (DIGITS.charAt(i) === ".") {
          out.push(text("lab", x - 18, 62, vi ? "," : ".", "middle", 'style="font-size:40px"'));
          continue;
        }
        p = k < 1 ? 1 : chance(k, m.u);
        out.push(text("lab", x, 62, DIGITS.charAt(i), "middle", 'style="font-size:40px" fill-opacity="' + (0.28 + 0.72 * p).toFixed(2) + '"'));
        if (k >= 1) {
          q = 100 * p;
          out.push('<line class="tick" x1="' + x + '" x2="' + x + '" y1="72" y2="79"/>');
          out.push(text("num", x, 95, q < 0.1 ? "&lt; " + t.num(0.1, 1) : t.num(q, q < 1 ? 1 : 0)));
        }
        x += i === 0 ? 36 : 46;
      }
      out.push(text("lab", x - 10, 60, "g", "middle", 'style="font-size:20px"'));
      out.push(text("lab", 8, 122, vi ? "khả năng (%) giá trị đúng, làm tròn đến đây," : "chance in percent that the true value, rounded here,", "start", 'style="fill:color-mix(in srgb, ' + MARK + ' 78%, var(--ink, #1a1a1a))"'));
      out.push(text("lab", 8, 140, vi ? "cho cùng một số" : "gives the same number", "start", 'style="fill:color-mix(in srgb, ' + MARK + ' 78%, var(--ink, #1a1a1a))"'));
      return out.join("");
    },
  };
})());
