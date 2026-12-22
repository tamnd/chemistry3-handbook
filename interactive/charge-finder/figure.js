/* F4, chapter 3: the account of electrons as bars. The known atoms come first, the rest is filled up to the charge of the
   whole, and then it is shared. The numbers are in figure.yaml. The still twin is figs/F4/f4-03-permanganate-account.py. */
chbFigure("charge-finder", (function () {
  var W = 420, H = 178, X0 = 66, U = 40, TH = 34, UP = 34, LOW = 78;           // U is the length of one charge
  var PLUS = "#1D4ED8", MINUS = "#BE123C", MARK = "#0F6868";
  // the known atoms as [symbol, number of atoms, oxidation number], the unknown atom, how many there are, the charge
  var LIST = [
    { known: [["O", 1, -2]], sym: "Fe", n: 1, q: 0 }, { known: [["O", 3, -2]], sym: "Fe", n: 2, q: 0 },
    { known: [["O", 4, -2]], sym: "Fe", n: 3, q: 0 }, { known: [["O", 1, -2]], sym: "Cu", n: 2, q: 0 },
    { known: [["O", 2, -2]], sym: "Pb", n: 1, q: 0 }, { known: [["K", 1, 1], ["O", 4, -2]], sym: "Mn", n: 1, q: 0 },
    { known: [["O", 4, -2]], sym: "S", n: 1, q: -2 }, { known: [["H", 4, 1]], sym: "N", n: 1, q: 1 },
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function signed(n) { return n > 0 ? "+" + n : n < 0 ? "\u2212" + -n : "0"; }
  function bar(x, y, len, s, hex, open) {
    return '<rect fill="' + hex + '" fill-opacity="' + (open ? 0.05 : 0.16) + '" stroke-width="1.4" ' + (open ? 'stroke-dasharray="5 3" ' : "") + ink("stroke", hex) +
      ' x="' + (x + 1).toFixed(1) + '" y="' + y + '" width="' + (len * U - 2).toFixed(1) + '" height="' + TH + '" rx="4"/>' + text("lab", x + len * U / 2, y + 21, s);
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = LIST[v.what - 1], sum = 0;
      f.known.forEach(function (k) { sum += k[1] * k[2]; });
      var rest = f.q - sum, x = rest / f.n;
      return { known: sum, whole: f.q, rest: rest, x: x,
        say: v.step === 1 ? "known" : v.step === 2 ? "rest" : f.n === 1 ? "one" : rest % f.n === 0 ? "share" : "mean" };
    },
    draw: function (v, m, t) {
      var f = LIST[v.what - 1], out = [], vi = t.lang === "vi", end = { up: X0, low: X0 }, i, row, y, hex, len;
      function add(s, n, x, open) {
        row = x > 0 ? "up" : "low"; y = x > 0 ? UP : LOW; hex = x > 0 ? PLUS : MINUS; len = Math.abs(x);
        for (i = 0; i < n; i++) { out.push(bar(end[row], y, len, s, hex, open)); end[row] += len * U; }
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", X0 - 10, UP + 21, vi ? "dương" : "plus", "end") + text("lab", X0 - 10, LOW + 21, vi ? "âm" : "minus", "end"));
      f.known.forEach(function (k) { add(k[0] + (Math.abs(k[2]) > 1 ? " " + signed(k[2]) : ""), k[1], k[2], false); });
      if (v.step === 2) add(f.n > 1 ? f.n + " " + f.sym + ": " + signed(m.rest) : f.sym + ": " + signed(m.rest), 1, m.rest, true);
      if (v.step === 3) add(f.sym + (Math.abs(m.x) > 1 && m.x === Math.round(m.x) ? " " + signed(m.x) : ""), f.n, m.x, false);
      if (v.step > 1) {
        var a = Math.min(end.up, end.low), b = Math.max(end.up, end.low);
        out.push('<line stroke-width="1.6" stroke-dasharray="5 3" ' + ink("stroke", MARK) + ' x1="' + a + '" y1="22" x2="' + a + '" y2="122"/>');
        if (b > a) out.push(text("lab", a + 6, 128, (vi ? "điện tích " : "charge ") + Math.abs(m.whole) + (m.whole > 0 ? "+" : "\u2212"), "start"));
      }
      var line = f.sym + ": ?";
      if (v.step === 2) line = (f.n > 1 ? f.n + " " + f.sym : f.sym) + ": " + signed(m.whole) + " \u2212 (" + signed(m.known) + ") = " + signed(m.rest);
      if (v.step === 3) line = f.sym + ": " + (f.n > 1 ? signed(m.rest) + " / " + f.n + (m.x === Math.round(m.x) ? " = " + signed(m.x) : (vi ? ", một số trung bình" : ", a mean")) : signed(m.x));
      out.push(text("lab", X0, 152, line, "start"));
      return out.join("");
    },
  };
})());
