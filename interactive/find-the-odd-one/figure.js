/* F5, chapter 3: the 133 readings of the run vo201 (Frere and Verlaine, CC BY 4.0), one of them changed by us, seen through a
   window. The still twin is figs/F5/f5-03-look.py. */
chbFigure("find-the-odd-one", (function () {
  var W = 440, H = 260, X0 = 62, X1 = 425, Y0 = 212, Y1 = 26, ODD = 38, BLUE = "#1D4ED8", ORANGE = "#B45309";
  /* the absorbance times 10000 */
  var RUN = [
    534, 547, 558, 569, 580, 591, 602, 613, 624, 635, 646, 656, 667, 678, 688, 698, 708, 718, 729, 739, 750, 760,
    772, 782, 791, 802, 811, 821, 831, 841, 851, 860, 870, 879, 889, 899, 908, 917, 927, 936, 945, 955, 964, 973,
    982, 991, 1000, 1010, 1018, 1027, 1036, 1044, 1053, 1062, 1071, 1079, 1087, 1095, 1103, 1112, 1120, 1128, 1137, 1145, 1153, 1161,
    1169, 1177, 1184, 1193, 1200, 1208, 1216, 1223, 1231, 1237, 1244, 1252, 1260, 1267, 1275, 1282, 1289, 1296, 1303, 1310, 1317, 1324,
    1331, 1338, 1345, 1352, 1359, 1366, 1372, 1379, 1385, 1392, 1399, 1406, 1412, 1419, 1425, 1432, 1439, 1446, 1451, 1458, 1465, 1472,
    1477, 1484, 1490, 1496, 1503, 1508, 1513, 1520, 1524, 1529, 1534, 1540, 1546, 1552, 1557, 1561, 1567, 1572, 1577, 1582, 1588, 1593,
    1598
  ];
  RUN[ODD] = 972;                                  /* 0.0927 in the file, 0.0972 here */

  function part(v) {
    var a = Math.min(v.first, 134 - v.wide) - 1, p = RUN.slice(a, a + v.wide);
    return { a: a, p: p, low: Math.min.apply(null, p), high: Math.max.apply(null, p) };
  }
  function has(s) { return s.a <= ODD && ODD < s.a + s.p.length; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = part(v), share = has(s) ? 4500 / (s.high - s.low) : 0;
      return { low: s.low / 10000, high: s.high / 10000, share: share, say: !has(s) ? "out" : share >= 10 ? "seen" : "small" };
    },
    draw: function (v, m, t) {
      var s = part(v), n = s.p.length, vi = t.lang === "vi", room = 0.06 * (s.high - s.low);
      function x(k) { return X0 + 10 + (X1 - X0 - 20) * (k - s.a) / (n - 1); }
      function y(q) { return Y0 - (Y0 - Y1) * (q - s.low + room) / (s.high - s.low + 2 * room); }
      function text(a, b, words, how, size) {
        return '<text x="' + a.toFixed(1) + '" y="' + b.toFixed(1) + '" font-size="' + (size || 13) + '" text-anchor="' + how + '" fill="currentColor">' + words + "</text>";
      }
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<path d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      [s.low, s.high].forEach(function (q) {
        out.push('<path d="M' + (X0 - 5) + " " + y(q).toFixed(1) + "H" + X0 + '" stroke="currentColor"/>' + text(X0 - 8, y(q) + 4, (q / 10000).toFixed(4), "end"));
      });
      [s.a, s.a + n - 1].forEach(function (k) {
        out.push('<path d="M' + x(k).toFixed(1) + " " + Y0 + 'v5" stroke="currentColor"/>' + text(x(k), Y0 + 19, (k / 2).toFixed(1) + " s", "middle"));
      });
      out.push(text((X0 + X1) / 2, Y0 + 19, vi ? "thời gian" : "time", "middle") + text(X0, 15, vi ? "độ hấp thụ" : "absorbance", "middle"));
      s.p.forEach(function (q, k) {
        out.push('<circle cx="' + x(s.a + k).toFixed(1) + '" cy="' + y(q).toFixed(1) + '" r="' + (n > 60 ? 1.9 : 3.2) + '" fill="currentColor"/>');
      });
      if (m.say === "seen") {
        out.push('<circle cx="' + x(ODD).toFixed(1) + '" cy="' + y(RUN[ODD]).toFixed(1) + '" r="9" fill="none" stroke-width="2" style="stroke:color-mix(in srgb, ' + ORANGE + ' 76%, var(--ink, #1a1a1a))"/>');
      }
      /* the whole column as a bar, with the window on it */
      out.push('<rect x="' + X0 + '" y="243" width="' + (X1 - X0) + '" height="9" fill="none" stroke="currentColor"/>');
      out.push('<rect x="' + (X0 + (X1 - X0) * s.a / 133).toFixed(1) + '" y="243" width="' + ((X1 - X0) * n / 133).toFixed(1) + '" height="9" fill="' + BLUE + '" fill-opacity="0.45"/>');
      out.push(text(X0 - 8, 252, vi ? "cả cột" : "all", "end", 12));
      return decimals(out.join(""), t);
    },
  };
})());
