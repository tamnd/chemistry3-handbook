/* P10, chapter 7: a radiocarbon age laid on the curve IntCal20, and the chance of each year from 900 to 1 BC. See figure.yaml.
   The curve is that of Reimer and 41 others, Radiocarbon 62 (2020) 725, doi 10.1017/RDC.2020.41, licence CC BY 4.0. RISE has one letter for each
   year from 1950 to 2849 cal BP: how far the curve rises from the year before. DOUBT has the doubt of the curve in the same way. */
chbFigure("old-one-count-two-dates", (function () {
  var W = 460, H = 350, L = 48, R = 440, TOP = 34, FOOT = 206, LOW = 306, ROOM = 62, START = 2033, NEW = 1950, SHARE = 0.9545;
  var RISE = "NQPOOMMLLKJJKJKLLMNNNNNONONNNNNNOPPPPQQRQRQRRRQRRRRRRRQRQQQPONNNMMMLMLLMLLMLMMLMMMMNMNONPOPPPPPPPPOPOOOPOOOOONONONNONONONOONONNMNMMMMMNMMNMM" +
    "NMNMOOOOPPPPOOOONONNOOOOOPPPPQQQQRQQQPPONMNLMLMLMNMNOOPQQQRSSRSSSRRRQQPOONMMMMLMLNMNNOOPQRRSRRRQOONLMKLKLKMMMMNNONOOPOOPOPOOOOONNNNMMLMLLLLK" +
    "LLLLLLLMMMMMNNNMNNONNNMNNMNMMMLMLLKLKLKLLKLKLLMLMMMNNNOOOPPQQQQQRRRQRRRRRRQRQQQPQOPPOOOOOOOOOONPOOOPPPPQQQRRRRRSSSSSSSSSTSSRSSRSRQRQQQPQPPPO" +
    "POOONONNNNNMNMMMMMMMMMMMMMNMNNONONOOOOOOOOONNONNNNNONNNOONOONOOONONONONNNNNNMNNMMMNMMNNMNONOOPPOPPPPOOONNMMLLMLMMMNOOPQRRRSRSRRRQPOONNNNMMNM" +
    "NONOOPOPOPOOOOMNNMMMMMNMNONPOPPPQPPPPPONNNMMMMLLLLLMLMMMNNOOOOPOPOONMMMMLLLMMMMNMMLLKKKKKKKJJKJKLMOQTUWVVUSSQQRQPPOMMLKJJKJLKLLLLKKLKKLLMLNM" +
    "ONOOMMLKJJKLMNPPQRPPOOOONOMNNNOOOOOOPOOOOOOOOPQQQRQPQPPQPPPPOONNOOPPPRRRRSSSRRRQONMNMOPQQRRRSRRQQQPPQQSRTTTTTSRQQOPPOPPPPOOOOOOOQRRRQRPQPPOP" +
    "OONONOONONNNNNNONNMNNNNMNMNMMMMMMMMLMLMLMLMMNMNONOPPPQQQQQRQ";
  var DOUBT = "DDDDDDDDDDDDDDDDDDEEEEDDDDDDDDCDCCCCCCDDDDDDDDDDDDDDDDCCDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDDEEE" +
    "EEEEEEEEEEEEFFFEEEEEEEEDDDDDEEEEEEEEEEFFEEEEEEEEEEEEEEEEEEEEEEEEEDDDDEEEDDDDDDEEEEEEEEEEEEEDDDEEEEEEDDDEEEFFFGGGGFFFFFEEEEEFFFFFGGFFFFFEEEEE" +
    "EEEEEEEEEEEEEEDDDDDDDDDDEEEFFFFFFFEEEEEDDDDDDDEEEEFFFFFFFFFFEEEDDDDCCCCCCCCCCCCCCCCCCCCCBBBBBBBCCCCCCCDDDDCCCCCCCCBBBBBCCCCCCCDDDDDCCCCCCCCC" +
    "CCCCCCCCDDDDCCCCCCCCCCCDDDDDDDDCCCCCCDDDDDDDDCCCCCCDDDDDDDCCCCCDDDDDDCCCCCCCDDDDDDDCCCCCDDDDDDDCCCCCCCDDDCCCCCCCCCDDDDDCCCCCCCDDDDDCCCCCCCDD" +
    "DDDDCCCCCCDDDDDDDDCCCCCCDDDCCCCCCCDDDDDDDCCCCCCCCCCCDDDCCCCCCCCBBBBBBBBBBABBBBBBBBBAAAAAABBBAAAAAAAAAAAAAAAAAAAAAAAAAABBBBAAAAABBAAAAAAAAAAA" +
    "AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABBBBBBBBBBBBBBBBBAAAAAAAAAAAAAAAAAAAAAAAAAABAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAABBBBB" +
    "BBBBBBBBBBBBBCCDDEFGHHHHHHGGGGHHIIIIIIIHHHHHHHHHHIHHHHGGGGGG";
  var AGE = [], U = [], i;
  for (i = 0; i < RISE.length; i++) { AGE.push((i ? AGE[i - 1] : START) + RISE.charCodeAt(i) - 78); U.push(DOUBT.charCodeAt(i) - 65 + 11); }
  function ink(c) { return "color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (colour ? ' style="fill:' + ink(colour) + '"' : "") + ">" + s + "</text>";
  }
  function sx(bc) { return R - (R - L) * bc / 900; }
  function sy(a) { return FOOT - (FOOT - TOP) * (a - 2000) / 800; }
  /* the chance of each year, and the pieces with the likeliest years that hold the share: first year BC, last year BC, part */
  function count(v) {
    var p = [], sum = 0, order = [], kept = [], held = 0, out = [], j, k;
    for (j = 0; j < AGE.length; j++) { k = v.u * v.u + U[j] * U[j]; p.push(Math.exp(-(v.age - AGE[j]) * (v.age - AGE[j]) / (2 * k)) / Math.sqrt(k)); sum += p[j]; order.push(j); }
    for (j = 0; j < p.length; j++) p[j] /= sum;
    order.sort(function (a, b) { return p[b] - p[a] || a - b; });
    for (j = 0; j < order.length && held < SHARE; j++) { kept[order[j]] = true; held += p[order[j]]; }
    for (j = p.length - 1; j >= 0; j--) {
      if (!kept[j]) continue;
      if (out.length && out[out.length - 1][1] === j + 2) { out[out.length - 1][1] = j + 1; out[out.length - 1][2] += p[j]; } else out.push([j + 1, j + 1, p[j]]);
    }
    return { p: p, pieces: out };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = count(v).pieces, n = r.length, all = 0;
      r.forEach(function (q) { all += q[0] - q[1] + 1; });
      return { n: n, first: r[0][0], last: r[n - 1][1], years: all, say: n === 1 ? "one" : n === 2 ? "two" : "more" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], c = count(v), top = Math.max.apply(null, c.p), j, d = "", up = "", down = "", end = -99, blue = ink("#1D4ED8");
      function hill(a, b) {
        var s = "M" + t.f2(sx(a)) + " " + LOW, k;
        for (k = a; k >= b; k--) s += "L" + t.f2(sx(k)) + " " + t.f2(LOW - ROOM * c.p[k - 1] / top);
        return s + "L" + t.f2(sx(b)) + " " + LOW + "Z";
      }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [2000, 2200, 2400, 2600, 2800].forEach(function (q) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(sy(q)) + '" x2="' + R + '" y2="' + t.f2(sy(q)) + '"/>');
        out.push(text("num", L - 6, sy(q) + 4, vi ? String(q).replace(/^2/, "2.") : String(q).replace(/^2/, "2,"), "end"));
      });
      out.push('<rect x="' + L + '" y="' + t.f2(sy(v.age + v.u)) + '" width="' + (R - L) + '" height="' + t.f2(sy(v.age - v.u) - sy(v.age + v.u)) + '" fill="#1D4ED8" fill-opacity="0.25"/>');
      for (j = 899; j >= 0; j -= 3) {
        d += (d ? "L" : "M") + t.f2(sx(j + 1)) + " " + t.f2(sy(AGE[j]));
        up += (up ? "L" : "M") + t.f2(sx(j + 1)) + " " + t.f2(sy(AGE[j] + U[j]));
        down = "L" + t.f2(sx(j + 1)) + " " + t.f2(sy(AGE[j] - U[j])) + down;
      }
      out.push('<path d="' + up + down + 'Z" fill="#C2410C" fill-opacity="0.3"/>');
      out.push('<path d="' + d + '" fill="none" stroke-width="2" style="stroke:' + ink("#C2410C") + '"/>');
      out.push('<path d="' + hill(900, 1) + '" fill="#1D4ED8" fill-opacity="0.18"/>');
      c.pieces.forEach(function (q) {
        var x = sx((q[0] + q[1]) / 2), s = (100 * q[2]).toFixed(0) + (vi ? "%" : " %");
        out.push('<path d="' + hill(q[0], q[1]) + '" fill="#1D4ED8" fill-opacity="0.45"/>');
        if (q[2] >= 0.045 && x - end > 36) { out.push(text("num", x, LOW - ROOM - 8, s, "middle", "#1D4ED8")); end = x; }
      });
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + '" fill="none"/><path class="axis" d="M' + L + " " + LOW + "H" + (R + 6) + '" fill="none"/>');
      [900, 700, 500, 300, 100].forEach(function (q) {
        out.push('<line class="axis" x1="' + t.f2(sx(q)) + '" y1="' + LOW + '" x2="' + t.f2(sx(q)) + '" y2="' + (LOW + 4) + '"/>');
        out.push(text("num", sx(q), LOW + 17, q));
      });
      out.push('<line x1="' + L + '" y1="' + t.f2(sy(v.age)) + '" x2="' + R + '" y2="' + t.f2(sy(v.age)) + '" stroke-width="1.2" stroke-dasharray="4 3" style="stroke:' + blue + '"/>');
      out.push(text("lab", 6, 18, vi ? "tuổi cacbon phóng xạ BP" : "radiocarbon age BP", "start"));
      out.push(text("lab", (L + R) / 2, LOW + 36, vi ? "năm trước Công nguyên, và khả năng của từng năm" : "year BC, and the chance of each year"));
      return out.join("");
    }
  };
})());
