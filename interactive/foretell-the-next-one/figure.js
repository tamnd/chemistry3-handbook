/* S13, chapter 11: the melting points of group 1, and a guess for one of them. */
chbFigure("foretell-the-next-one", (function () {
  var W = 400, H = 250, NAME = ["Li", "Na", "K", "Rb", "Cs", "Fr"], M = [180.5, 97.8, 63.7, 39.3, 28.5], LOW = 17.7, HIGH = 28.5;

  function X(i) { return 74 + 58 * i; }
  function Y(v) { return 210 - 0.9 * v; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = v.k - 1, off = i < 5 ? v.guess - M[i] : 0, say;
      if (i === 5) say = v.guess >= LOW && v.guess <= HIGH + 0.5 ? "nobody" : "odd";
      else say = Math.abs(off) < 6 ? "near" : off > 0 ? "high" : "low";
      return { last: M[i - 2] - M[i - 1], mine: M[i - 1] - v.guess, say: say };
    },
    draw: function (v, m, t) {
      var i = v.k - 1, k, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      for (k = 0; k <= 200; k += 50) out.push('<path class="grid" d="M44 ' + Y(k) + 'H390"/>', text("num", 38, Y(k) + 4, t.num(k, 0), "end"));
      out.push('<path class="axis" d="M44 20V' + Y(0) + 'H390"/>', text("lab", 44, 14, t.lang === "vi" ? "nóng chảy ở (°C)" : "melts at (°C)", "start"));
      for (k = 0; k < 6; k++) out.push(text(k === i ? "lab" : "num", X(k), Y(0) + 18, NAME[k]));
      for (k = 0; k < i; k++) {
        if (k) out.push('<path class="line" fill="none" d="M' + X(k - 1) + " " + t.f2(Y(M[k - 1])) + "L" + X(k) + " " + t.f2(Y(M[k])) + '"/>');
        out.push('<circle class="fill-a" r="4.5" cx="' + X(k) + '" cy="' + t.f2(Y(M[k])) + '"/>', text("num", X(k) + 8, t.f2(Y(M[k]) - 6), t.num(M[k], 1), "start"));
      }
      out.push('<path class="ref" d="M' + X(i - 1) + " " + t.f2(Y(M[i - 1])) + "L" + X(i) + " " + t.f2(Y(v.guess)) + '"/>');
      if (m.say === "near") out.push('<circle class="line" fill="none" r="8" cx="' + X(i) + '" cy="' + t.f2(Y(M[i])) + '"/>');
      out.push('<circle class="fill-b" r="4.5" cx="' + X(i) + '" cy="' + t.f2(Y(v.guess)) + '"/>', text("lab", X(i), t.f2(Y(v.guess) - 13), t.num(v.guess, 0)));
      return out.join("");
    },
  };
})());
