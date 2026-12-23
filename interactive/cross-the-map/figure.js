/* S15, chapter 3: a walk on the map from grams to moles to particles, one road at a time.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-03-cross-the-map.py. */
chbFigure("cross-the-map", (function () {
  var W = 400, H = 170, MARK = "#0F6868", NA = 6.02214076e23;
  var THINGS = [["C\u2081\u2082H\u2082\u2082O\u2081\u2081", 342.3], ["H\u2082O", 18.02], ["NaCl", 58.44], ["Au", 197.0]];
  var X = [52, 200, 348], TW = 48, TH = 22, Y = 88;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle">' + s + "</text>"; }
  function up(s) { return '<tspan dy="-4" font-size="9">' + s + "</tspan>"; }
  function town(i, name, value, here) {
    return '<rect class="axis" ' + (here ? 'fill="' + MARK + '" fill-opacity="0.2" stroke-width="2.2"' : 'fill="none"') + ' x="' + (X[i] - TW) + '" y="' + (Y - TH)
      + '" width="' + 2 * TW + '" height="' + 2 * TH + '" rx="6"/>' + text("lab", X[i], Y - 5, name) + text("lab", X[i], Y + 13, value);
  }
  function road(i, open) {
    var a = X[i] + TW + 5, b = X[i + 1] - TW - 5;
    if (!open) return '<line class="ref" stroke-dasharray="4 4" x1="' + a + '" y1="' + Y + '" x2="' + b + '" y2="' + Y + '"/>';
    return '<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + a + '" y1="' + Y + '" x2="' + (b - 6) + '" y2="' + Y + '"/><path ' + ink("fill", MARK)
      + ' d="M' + b + "," + Y + " L" + (b - 7) + "," + (Y - 4) + " L" + (b - 7) + "," + (Y + 4) + ' Z"/>';
  }
  function three(x) { return x >= 100 ? 0 : x >= 10 ? 1 : x >= 1 ? 2 : x >= 0.1 ? 3 : x >= 0.01 ? 4 : 5; }   // three digits

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = v.m / THINGS[v.thing - 1][1];
      return { n: n, N: n * NA / 1e21, say: v.step === 0 ? "start" : v.step === 1 ? "middle" : "end" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", a = THINGS[v.thing - 1], N = m.N * 1e21, e = Math.floor(Math.log(N) / Math.LN10 + 1e-12);
      if (t.num(N / Math.pow(10, e), 1) === t.num(10, 1)) e += 1;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(text("lab", X[1], 24, a[0]));
      out.push(town(0, vi ? "khối lượng" : "mass", t.num(v.m, 0) + " g", v.step === 0));
      out.push(town(1, vi ? "số mol" : "moles", v.step > 0 ? t.num(m.n, three(m.n)) + " mol" : "?", v.step === 1));
      out.push(town(2, v.thing === 3 ? (vi ? "số cặp" : "pairs") : v.thing === 4 ? (vi ? "số nguyên tử" : "atoms") : vi ? "số phân tử" : "molecules",
        v.step > 1 ? t.num(N / Math.pow(10, e), 1) + " \u00d7 10" + up(e) : "?", v.step === 2));
      out.push(road(0, v.step > 0) + road(1, v.step > 1));
      if (v.step > 0) out.push(text("lab", 126, Y - 32, "\u00f7 " + t.num(a[1], a[1] < 100 ? 2 : 1)) + text("lab", 126, Y + 40, vi ? "đường thứ nhất" : "first road"));
      if (v.step > 1) out.push(text("lab", 274, Y - 32, "\u00d7 " + t.num(6.02, 2) + " \u00d7 10" + up(23)) + text("lab", 274, Y + 40, vi ? "đường thứ hai" : "second road"));
      return out.join("");
    },
  };
})());
