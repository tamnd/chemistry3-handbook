/* Q2, chapter 9: the total energy of 108 balls for five time steps; see figure.yaml. D: ten-thousandths of a kJ/mol, one number each G ps. */
chbFigure("choose-the-time-step", (function () {
  var W = 460, H = 290, X0 = 50, X1 = 446, FOOT = 236, TOP = 40, LOW = -0.02, HIGH = 0.1;
  var G = {"20": 0.1, "40": 0.08, "60": 0.06, "80": 0.08, "100": 0.1}, HUE = { "20": "#C2410C", "40": "#0F6868", "60": "#1D4ED8", "80": "#BE123C", "100": "#BE123C" };
  var D20 = [0,17,7,7,11,15,9,5,3,10,13,3,6,14,12,7,13,9,7,11,2,3,11,14,-3,21,2,12,8,3,-1,17,-3,18,6,10,4,24,5,12,9,-1,9,6,22,10,17,14,4,10,10,15,25,8,12,4,21,5,0,
    1,-1,17,10,12,11,17,6,13,7,20,1,18,-7,14,11,8,12,16,11,10,8,9,7,16,11,5,15,10,0,21,9,26,2,15,11,-11,20,16,1,19,8];
  var D40 = [0,89,59,29,63,52,77,34,29,103,16,36,27,79,54,31,87,27,123,23,64,55,59,26,116,1,28,105,10,120,4,89,15,38,64,88,52,-3,85,-3,74,32,77,49,47,53,76,58,20,
    101,34,77,88,8,67,59,21,78,25,68,52,39,39,65,78,42,64,37,75,34,43,74,23,53,36,45,130,3,68,49,81,38,66,63,46,69,46,11,74,36,95,68,30,118,26,35,55,116,
    20,78,34,64,64,83,62,26,124,28,71,59,65,52,72,39,69,68,40,56,58,85,24,33,104,65,53,87];
  var D60 = [0,258,233,156,127,190,302,114,300,157,207,106,394,245,219,419,320,414,287,396,315,434,332,477,441,285,447,455,194,423,350,383,593,471,517,444,629,461,
    630,470,610,529,608,554,577,559,580,558,551,473,500,596,630,507,553,429,499,416,372,417,468,343,171,321,233,419,244,356,222,361,372,360,435,273,447,
    309,237,588,351,295,409,347,488,371,381,389,440,389,499,355,476,402,497,383,439,591,514,793,549,624,609,596,702,696,498,655,606,697,527,515,731,749,
    659,546,621,707,619,656,670,672,651,651,597,579,786,666,726,633,672,807,568,759,617,701,671,773,674,644,699,823,687,813,912,744,957,698,760,776,854,
    706,629,850,577,677,673,734,621,681,698,692,694,754,533,632,762,609,681,719];
  var D80 = [0,1211,1346,1278,1865,1735,2357,2637,2674,3525,4524,6841,12392,15429,32190,90000];
  var D100 = [0,4163,12158,90000,90000];
  var D = { "20": D20, "40": D40, "60": D60, "80": D80, "100": D100 };
  function text(c, x, y, s, anchor, color) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (color ? ' style="fill:' + ink(color) + '"' : "") + ">" + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function X(s) { return X0 + (X1 - X0) * s / 10; }
  function Y(e) { return FOOT - (FOOT - TOP) * (e - LOW) / (HIGH - LOW); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { part: 1307 / v.dt, top: Math.max.apply(null, D[v.dt]) / 1e4, say: v.dt < 30 ? "flat" : v.dt < 50 ? "shakes" : v.dt < 70 ? "climbs" : "flies" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", list = D[v.dt], i, e, last = 0, s;
      [0, 0.05, 0.1].forEach(function (y) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(y)) + '" y2="' + t.f2(Y(y)) + '"/>' + text("num", X0 - 6, Y(y) + 4, y, "end"); });
      for (i = 0; i < list.length && i * G[v.dt] < 10.03; i++) {
        e = list[i] / 1e4;
        if (e > HIGH) { s = (HIGH - last) / (e - last); d += "L" + t.f2(X((i - 1 + s) * G[v.dt])) + " " + t.f2(Y(HIGH)); break; }
        d += (i ? "L" : "M") + t.f2(X(Math.min(10, i * G[v.dt]))) + " " + t.f2(Y(e));
        last = e;
      }
      out += '<path d="' + d + '" style="fill:none;stroke:' + ink(HUE[v.dt]) + ';stroke-width:2"/>';
      if (v.dt > 70) out += text("lab", X(0.4), Y(0.09), vi ? "đường ra khỏi hình" : "the line leaves the picture", "start", HUE[v.dt]);
      out += '<path class="axis" d="M' + X0 + " " + TOP + "V" + FOOT + "H" + X1 + '" style="fill:none"/>';
      [0, 2, 4, 6, 8, 10].forEach(function (x) { out += '<line class="axis" x1="' + t.f2(X(x)) + '" x2="' + t.f2(X(x)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(x) - (x > 9 ? 4 : 0), FOOT + 17, x); });
      out += text("lab", 8, 20, vi ? "năng lượng toàn phần trừ lúc đầu, kJ/mol" : "total energy minus start, kJ/mol", "start") + text("lab", X1, 20, v.dt + " fs", "end", HUE[v.dt]);
      return decimals(out + text("lab", (X0 + X1) / 2, FOOT + 40, vi ? "thời gian, ps" : "time, ps"), t);
    }
  };
})());
