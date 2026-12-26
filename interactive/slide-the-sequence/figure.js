/* B1, chapter 12: the melting of six short helices. The strands are invented, and each pairs with a copy of itself. The numbers are the sums over neighbours of
   data/B1/dna-neighbours, in kJ/mol and in J/(mol K), without the part for two equal strands. The still picture is figs/B1/b1-12-slide-the-sequence.py. */
chbFigure("slide-the-sequence", (function () {
  var W = 440, H = 280, X0 = 46, Y0 = 226, PX = 2.45, PY = 176, GAS = 8.314, DNA = "#1E3A8A", PALE = "#A9B6D6", HOT = "#C2410C", LOW = -20;
  var STRANDS = [
    ["ATATATAT", -191.5, -574.5],
    ["AAAATTTT", -209.5, -608.4],
    ["ATACGTAT", -215.8, -615.8],
    ["ACGTACGT", -240.1, -657.1],
    ["GGGGCCCC", -241.2, -625.3],
    ["CGCGCGCG", -299.8, -784.9]];
  function melts(s, amount) { return 1000 * s[1] / (s[2] - GAS * Math.log(2) + GAS * Math.log(amount)) - 273.15; }
  function paired(s, celsius, amount) {
    var a = 2 * amount * Math.exp(-1000 * s[1] / (GAS * (celsius + 273.15)) + s[2] / GAS - Math.log(2));
    return a > 1e12 ? 1 : (2 * a + 1 - Math.sqrt(4 * a + 1)) / (2 * a);
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var amount = Math.pow(10, v.power - 6), melt = melts(STRANDS[Math.round(v.strand) - 1], amount);
      return { melt: melt, say: melt < 0 ? "cold" : v.strand <= 2 ? "same" : v.strand <= 4 ? "mixed" : "strong" };
    },
    draw: function (v, m, t) {
      var f2 = t.f2, vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', amount = Math.pow(10, v.power - 6), chosen = Math.round(v.strand) - 1;
      function at(x, y) { return [X0 + PX * (x - LOW), Y0 - PY * y]; }
      function text(x, y, s, anchor, colour) { return '<text class="lab" x="' + f2(x) + '" y="' + f2(y) + '" text-anchor="' + anchor + '"' + (colour ? ' style="fill:' + colour + '"' : "") + ">" + s + "</text>"; }
      function line(a, b, cls, more) { return '<line' + (cls ? ' class="' + cls + '"' : "") + ' x1="' + f2(a[0]) + '" y1="' + f2(a[1]) + '" x2="' + f2(b[0]) + '" y2="' + f2(b[1]) + '"' + (more || "") + "/>"; }
      [0.5, 1].forEach(function (y) { out += line(at(LOW, y), at(90, y), "grid") + text(X0 - 6, at(0, y)[1] + 4, t.num(y, y < 1 ? 1 : 0), "end"); });
      out += line(at(LOW, 0), at(90, 0), "axis") + line(at(LOW, 0), at(LOW, 1.04), "axis") + text(X0 - 6, Y0 + 4, "0", "end");
      [-20, 0, 20, 40, 60, 80].forEach(function (x) { out += line(at(x, 0), [at(x, 0)[0], Y0 + 4], "axis") + text(at(x, 0)[0], Y0 + 18, t.num(x, 0), "middle"); });
      out += text(at(35, 0)[0], Y0 + 38, vi ? "nhiệt độ, °C" : "temperature, °C", "middle") + text(12, 20, vi ? "phần mạch nằm trong chuỗi xoắn" : "part of the strands in a helix", "start");
      function curve(s, ink, wide) {
        for (var x = LOW, d = ""; x <= 90; x += 1) { var q = at(x, paired(s, x, amount)); d += (d ? "L" : "M") + f2(q[0]) + " " + f2(q[1]); }
        return '<path fill="none" stroke="' + ink + '" stroke-width="' + wide + '" d="' + d + '"/>';
      }
      STRANDS.forEach(function (s, k) { if (k !== chosen) out += curve(s, PALE, 1.5); });
      out += curve(STRANDS[chosen], HOT, 3);
      if (m.melt > LOW) {
        var p = at(m.melt, 0.5);
        out += line(p, at(m.melt, 0), "", ' stroke="' + HOT + '" stroke-width="1.6" stroke-dasharray="5 4"') + '<circle cx="' + f2(p[0]) + '" cy="' + f2(p[1]) + '" r="5" fill="' + HOT + '"/>';
      }
      out += text(332, 44, vi ? "mạch tự đặt ra:" : "invented strands:", "start");
      STRANDS.forEach(function (s, k) { out += text(332, 66 + 20 * k, (k + 1) + "  " + s[0], "start", k === chosen ? HOT : DNA); });
      return out;
    },
  };
})());
