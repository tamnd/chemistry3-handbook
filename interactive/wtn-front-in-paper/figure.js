/* P8, chapter 3: the front of water in a strip of filter paper and the law of the square root. See figure.yaml. */
chbFigure("wtn-front-in-paper", (function () {
  var EDGE = "#174F86", MARK = "#C2410C", GREY = "#6B7280", TOP = 34, LOW = 206, MAX = 140,
    PTS = [[0.5, 25.2], [1, 33.9], [1.5, 41.8], [2, 45.9], [2.5, 50.7], [3, 55.2], [3.5, 59.2], [4, 62.9], [5, 69.3], [6, 75.2], [7, 80.3], [8, 84.3], [10, 92.0]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function line(x1, y1, x2, y2, hex, width, more) { return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function way(r, t) { return 1000 * Math.sqrt(0.07274 * r * 1e-6 * t * 60 / (2 * 1.002e-3)); }
  function yy(h) { return LOW - (LOW - TOP) * h / MAX; }
  function panel(x0, width, scale, v, t, name) {
    var out = "", k, x, pts = [];
    for (k = 0; k <= MAX; k += 20) out += '<line class="grid" x1="' + x0 + '" y1="' + f1(yy(k)) + '" x2="' + (x0 + width) + '" y2="' + f1(yy(k)) + '"/>' + text(x0 - 5, yy(k) + 4, t.num(k, 0), 'text-anchor="end"');
    [0, 1, 2, 4, 6, 8, 10].forEach(function (q) { x = x0 + width * scale(q); out += '<line class="grid" x1="' + f1(x) + '" y1="' + TOP + '" x2="' + f1(x) + '" y2="' + LOW + '"/>' + text(x, LOW + 15, t.num(q, 0), 'text-anchor="middle"'); });
    out += line(x0, TOP, x0, LOW, GREY, 1.2) + line(x0, LOW, x0 + width, LOW, GREY, 1.2);
    for (k = 0; k <= 80; k++) pts.push(f1(x0 + width * scale(10 * k * k / 6400)) + "," + f1(yy(way(v.r, 10 * k * k / 6400))));
    out += '<polyline points="' + pts.join(" ") + '" fill="none" stroke-width="2" style="' + ink("stroke", EDGE) + '"/>';
    PTS.forEach(function (p) { out += '<circle cx="' + f1(x0 + width * scale(p[0])) + '" cy="' + f1(yy(p[1])) + '" r="3" style="' + ink("fill", GREY) + '"/>'; });
    x = x0 + width * scale(v.t);
    out += line(x, LOW, x, yy(way(v.r, v.t)), MARK, 1.3, 'stroke-dasharray="4 3"') + '<circle cx="' + f1(x) + '" cy="' + f1(yy(way(v.r, v.t))) + '" r="4.5" style="' + ink("fill", MARK) + '"/>';
    return out + text(x0 + width / 2, LOW + 34, name, 'text-anchor="middle"');
  }
  return {
    view: "0 0 476 250",
    model: function (v) { var a = way(v.r, v.t); return { way: a, speed: a / (2 * v.t), say: v.r < 0.48 ? "low" : v.r > 0.58 ? "high" : v.t > 3 ? "late" : "early" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi";
      return '<rect class="bg" x="0" y="0" width="476" height="250"/>' + panel(38, 188, function (q) { return q / 10; }, v, t, vi ? "thời gian, phút" : "time, min") +
        panel(274, 188, function (q) { return Math.sqrt(q / 10); }, v, t, vi ? "phút, vạch chia theo căn bậc hai" : "min, spaced as the root") +
        text(12, 20, vi ? "chiều cao vệt nước, mm" : "height of the front, mm");
    }
  };
})());
