/* B3, chapter 8: the first words of the message of insulin with 0 to 4 letters put in. The first new letter stands at place 5, and the gap to the next one is a slider.
   The new letters are invented. The table is that of data/B3/genetic-code. The still twin is figs/B3/b3-08-one-two-three-in.py. */
chbFigure("one-two-three-in", (function () {
  var W = 440, H = 216, OLD = "AUGGCCCUGUGGAUGCGCCUCCUG", PUT = "GAUC", L = "UCAG", ONE = 14.6, X = 14;
  var CODE = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG";
  var BASE = { U: "#F3C9C0", C: "#C3D3F7", A: "#BFD3C6", G: "#F8E6B8" }, OILY = "AVLIMFWP", POLAR = "STNQCYH";
  function build(v) {
    var s = OLD, at = [];
    for (var k = 0; k < v.letters; k++) { var p = 4 + k * (v.gap + 1); s = s.slice(0, p) + PUT[k] + s.slice(p); at.push(p); }
    return { text: s, at: at };
  }
  function words(b) {
    var out = [], last = b.at.length ? b.at[b.at.length - 1] : -1;
    for (var i = 0; i + 3 <= b.text.length; i += 3) {
      var w = b.text.substr(i, 3), k = 16 * L.indexOf(w[0]) + 4 * L.indexOf(w[1]) + L.indexOf(w[2]);
      out.push({ i: i, one: CODE[k], old: i + 3 <= 4 || (b.at.length % 3 === 0 && i > last) });
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = words(build(v)), n = w.filter(function (a) { return a.old; }).length;
      return { read: w.length, old: n, say: ["none", "one", "two", "three", "four"][v.letters] };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function row(b, y, green) {
        var s = "", w = words(b);
        for (var k = 0; k < b.text.length; k++) {
          var hot = b.at.indexOf(k) >= 0, x = X + ONE * k;
          s += '<rect x="' + f2(x) + '" y="' + y + '" width="' + ONE + '" height="22" fill="' + (hot ? "#BE123C" : BASE[b.text[k]]) + '" stroke="#FFFFFF"/><text x="' + f2(x + ONE / 2) + '" y="' + (y + 16) + '" text-anchor="middle" font-size="13" fill="' + (hot ? "#FFFFFF" : "#111827") + '">' + b.text[k] + "</text>";
        }
        s += '<line class="axis" x1="' + f2(X + 1.5 * ONE) + '" y1="' + (y + 50) + '" x2="' + f2(X + (3 * w.length - 1.5) * ONE) + '" y2="' + (y + 50) + '"/>';
        w.forEach(function (a) {
          var x0 = X + ONE * a.i, c = x0 + 1.5 * ONE, ink = OILY.indexOf(a.one) >= 0 ? ["#F0DDCB", "#8A3D05"] : POLAR.indexOf(a.one) >= 0 ? ["#DCE6CF", "#3F6212"] : "KR".indexOf(a.one) >= 0 ? ["#D2DCF7", "#1E40AF"] : "DE".indexOf(a.one) >= 0 ? ["#F5CFD8", "#9F1239"] : ["#E1E3E6", "#374151"];
          var good = green && a.old;
          s += '<line x1="' + f2(x0 + 2) + '" y1="' + (y + 28) + '" x2="' + f2(x0 + 3 * ONE - 2) + '" y2="' + (y + 28) + '" stroke="' + (good ? "#15803D" : "#9CA3AF") + '" stroke-width="' + (good ? 4 : 1.5) + '"/>';
          s += '<circle cx="' + f2(c) + '" cy="' + (y + 50) + '" r="13" fill="' + ink[0] + '" stroke="' + ink[1] + '"/><text x="' + f2(c) + '" y="' + (y + 55) + '" text-anchor="middle" font-size="14" fill="' + ink[1] + '">' + a.one + "</text>";
        });
        return s;
      }
      return out + '<text class="lab" x="14" y="20">' + (vi ? "lời nhắn cũ" : "the old message") + '</text><text class="lab" x="14" y="122">' + (vi ? "lời nhắn mới; vạch xanh: từ cũ" : "the new message; green line: an old word") + "</text>" +
        row({ text: OLD, at: [] }, 28, false) + row(build(v), 130, true);
    },
  };
})());
