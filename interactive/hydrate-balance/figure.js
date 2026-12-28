/* F4, chapter 3: a sample of a hydrate on the balance. The reader chooses the count of water and drives the molecules out.
   The numbers are in figure.yaml. The still twin is figs/F4/f4-03-hydrate-balance.py. */
chbFigure("hydrate-balance", (function () {
  var W = 400, H = 176, X0 = 20, LONG = 360, Y = 52, TH = 40;
  var SALT = 24.305 + 32.06 + 4 * 15.999, WATER = 2 * 1.008 + 15.999, START = 2, LOSS = 51.4, ERROR = 1.9;
  var MARK = "#0F6868", BAND = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = Math.min(v.k, v.n), loss = 100 * k * WATER / (SALT + v.n * WATER);
      return { loss: loss, left: START * (1 - loss / 100),
        say: k < v.n ? "wet" : loss < LOSS - ERROR ? "low" : loss > LOSS + ERROR ? "high" : "fits" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k = Math.min(v.k, v.n), one = LONG * WATER / (SALT + v.n * WATER), end = X0 + LONG, i, x;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the band stands where the bar must end when all the water is out
      var a = end - LONG * (LOSS + ERROR) / 100, b = end - LONG * (LOSS - ERROR) / 100;
      out.push('<rect fill-opacity="0.22" ' + ink("fill", BAND) + ' x="' + a.toFixed(1) + '" y="34" width="' + (b - a).toFixed(1) + '" height="86"/>');
      out.push(text("lab", (a + b) / 2, 26, vi ? "đo được: muối khan kết thúc ở đây" : "measured: the dry salt ends here"));
      x = end - v.n * one;
      out.push('<rect fill="none" stroke-width="1.4" ' + ink("stroke", "#1D4ED8") + ' x="' + X0 + '" y="' + Y + '" width="' + (x - X0).toFixed(1) + '" height="' + TH + '"/>');
      out.push(text("lab", (X0 + x) / 2, Y + 25, "MgSO₄"));
      for (i = 0; i < v.n; i++) {
        var gone = i >= v.n - k;
        out.push('<rect fill="' + MARK + '" fill-opacity="' + (gone ? 0 : 0.2) + '" stroke-width="' + (gone ? 0.8 : 1.4) + '" ' + (gone ? 'stroke-dasharray="3 3" ' : "") + ink("stroke", MARK) +
          ' x="' + (x + i * one).toFixed(1) + '" y="' + Y + '" width="' + one.toFixed(1) + '" height="' + TH + '"/>');
        if (!gone && one > 20) out.push(text("num", x + (i + 0.5) * one, Y + 24, "H₂O"));
      }
      out.push(text("lab", X0, 142, (vi ? "Trên cân: " : "On the balance: ") + t.f2(m.left) + " g", "start"));
      out.push(text("lab", end, 142, (vi ? "đã mất: " : "gone: ") + t.f2(START - m.left) + " g", "end"));
      return decimals(out.join(""), t);
    },
  };
})());
