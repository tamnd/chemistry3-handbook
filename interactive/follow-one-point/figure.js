/* F5, chapter 13: the way back from one dot of a plot to its line in the file of the readings. Each run has its name, the line of
   its reading at 48 s, the last absorbance, and the readings at 0, 45, 48 and 51 s (Frère, Verlaine and Matagne 2023, CC BY 4.0, see
   data/P4/frere-enzyme). Start, rate and logarithm are computed from them as in the text. The still twin is
   figs/F5/f5-13-rebuild.py. */
chbFigure("follow-one-point", (function () {
  var W = 460, H = 250, HERE = "#B45309", CURVE = "#1D4ED8", RUNS = [
    ["201", 18, "0.217", "0.0534", "0.1345", "0.1385", "0.1425"],
    ["202", 41, "0.22", "0.0518", "0.1258", "0.1297", "0.1334"],
    ["203", 63, "0.221", "0.0526", "0.1301", "0.1342", "0.1382"],
    ["204", 85, "0.225", "0.0482", "0.1281", "0.1322", "0.1361"],
    ["205", 107, "0.22", "0.0564", "0.1377", "0.1418", "0.1458"],
    ["401", 130, "0.422", "0.0955", "0.2311", "0.2385", "0.2457"],
    ["402", 157, "0.427", "0.0870", "0.2277", "0.2354", "0.2428"],
    ["403", 179, "0.427", "0.0970", "0.2313", "0.2387", "0.2460"],
    ["404", 201, "0.433", "0.0923", "0.2335", "0.2412", "0.2486"],
    ["601", 223, "0.62", "0.1140", "0.2954", "0.3058", "0.3159"],
    ["602", 245, "0.64", "0.1095", "0.2895", "0.2997", "0.3099"],
    ["603", 267, "0.67", "0.1204", "0.2978", "0.3081", "0.3181"],
    ["604", 289, "0.65", "0.1248", "0.3074", "0.3181", "0.3285"],
    ["801", 313, "1", "0.1859", "0.4002", "0.4132", "0.4262"],
    ["802", 335, "0.99", "0.2286", "0.4442", "0.4575", "0.4706"],
    ["1001", 357, "1.21", "0.2729", "0.5252", "0.5412", "0.5570"],
    ["1002", 378, "1.27", "0.2636", "0.5144", "0.5301", "0.5450"],
    ["1003", 400, "1.22", "0.2678", "0.5008", "0.5154", "0.5301"]
  ];

  function rates(r) {
    var end = +r[2], start = (end - r[3]) / 0.015, at = +r[5] + 0.3 * (r[6] - r[5]), left = (end - at) / 0.015, time = 48.9 / 60;
    return { start: start, rate: (start - left) / time, log: Math.log(start / left) / time };
  }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function px(s) { return 34 + 2.3 * s; }
  function py(v) { return 206 - 7 * v; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = RUNS[v.dot - 1], q = rates(r);
      return { run: +r[0], line: r[1], start: q.start, rate: q.rate, log: q.log, say: r[0][0] === "2" ? "small" : q.start > 50 ? "large" : "between" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], r = RUNS[v.dot - 1], path = "", s;
      function words(x, y, w, anchor) { out.push('<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "start") + '">' + w + "</text>"); }
      function code(x, y, w) { out.push('<text x="' + x + '" y="' + y + '" font-size="13" font-family="monospace" fill="currentColor">' + w + "</text>"); }
      out.push('<path d="M' + px(0) + " " + py(25) + "V" + py(0) + "H" + px(75) + '" fill="none" stroke="currentColor" stroke-width="1.2"/>');
      [0, 20, 40, 60].forEach(function (x) { words(px(x), 222, x, "middle"); });
      [5, 10, 15, 20, 25].forEach(function (y) { words(28, py(y) + 4, y, "end"); });
      words(px(37), 242, vi ? "phẩm màu lúc đầu, µmol/L" : "dye at the start, µmol/L", "middle");
      words(8, 16, vi ? "tốc độ trung bình" : "mean rate");
      for (s = 0; s <= 72; s += 2) path += (s ? "L" : "M") + px(s).toFixed(1) + " " + py(37.7 * s / (48.7 + s)).toFixed(1);
      out.push('<path d="' + path + '" fill="none" stroke-width="1.6" ' + ink("stroke", CURVE) + "/>");
      RUNS.forEach(function (q, i) {
        var e = rates(q);
        if (i === v.dot - 1) out.push('<circle fill="none" stroke-width="2" ' + ink("stroke", HERE) + ' cx="' + px(e.start).toFixed(1) + '" cy="' + py(e.rate).toFixed(1) + '" r="8"/>');
        out.push('<circle cx="' + px(e.start).toFixed(1) + '" cy="' + py(e.rate).toFixed(1) + '" r="3.4" ' + (i === v.dot - 1 ? ink("fill", HERE) : 'fill="currentColor" fill-opacity="0.55"') + "/>");
      });
      words(232, 34, "rates.csv");
      out.push('<rect x="226" y="42" width="226" height="24" rx="4" fill="' + HERE + '" fill-opacity="0.16"/>');
      code(232, 58, [r[0], r[1], m.start.toFixed(2), m.rate.toFixed(2), m.log.toFixed(3)].join(","));
      out.push('<path d="M273 70V' + 146 + '" fill="none" stroke-width="1.8" ' + ink("stroke", HERE) + '/><path d="M268 138L273 147L278 138" fill="none" stroke-width="1.8" ' + ink("stroke", HERE) + "/>");
      words(284, 92, vi ? "dòng trong tệp" : "the line in the file");
      words(284, 116, "readings.csv");
      [["45.0", r[4]], ["48.0", r[5]], ["51.0", r[6]]].forEach(function (q, k) {
        var y = 140 + 26 * k;
        if (k === 1) out.push('<rect x="226" y="' + (y - 17) + '" width="226" height="24" rx="4" fill="' + HERE + '" fill-opacity="0.16"/>');
        code(236, y, r[1] - 1 + k);
        code(294, y, r[0] + "," + q[0] + "," + q[1]);
      });
      return out.join("");
    },
  };
})());
