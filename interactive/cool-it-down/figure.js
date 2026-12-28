/* O3, chapter 14: two places that change into each other, cooled down; see figure.yaml. */
chbFigure("cool-it-down", (function () {
  var W = 420, H = 250, R = 0.008314462618, KH = 2.083661912e10, GAP = 2500, MELT = Math.PI * GAP / Math.sqrt(2), WIDTH = 60, FLOOR = 196, HIGH = 150;

  function rate(p, T) { return KH * T * Math.exp(-p / (R * T)); }
  function melts(p) {                                  // the temperature at which the rate is MELT, by halving
    var a = 1e-3, b = 1000, i, c;
    for (i = 0; i < 80; i++) { c = (a + b) / 2; if (rate(p, c) < MELT) a = c; else b = c; }
    return (a + b) / 2;
  }
  // The two equal places at -GAP/2 and +GAP/2 with k exchanges per second each way: the real part of (a + b + 2k)/(ab - k^2).
  function shape(f, k) {
    var g = Math.PI * WIDTH + k, u = 2 * Math.PI * (f - GAP / 2), w = 2 * Math.PI * (f + GAP / 2);
    var re = g * g - u * w - k * k, im = g * (u + w), x = 2 * g + 2 * k, y = u + w;
    return (x * re + y * im) / (re * re + im * im);
  }
  function many(k, vi) {
    var e = Math.floor(Math.log10(k)), n;
    if (k < 0.01) return vi ? "dưới một lần trong 100 giây" : "less than once in 100 seconds";
    if (e < 6) {
      n = k < 10 ? k.toFixed(2) : String(Number(k.toPrecision(2)));
      if (vi) n = n.replace(".", ",");
      return (vi ? n.replace(/(\d\d)(\d{3})$/, "$1\u202f$2") : n.replace(/\B(?=(\d{3})+$)/g, ",")) + (vi ? " lần mỗi giây" : " per second");
    }
    n = (k / Math.pow(10, e)).toFixed(1);
    if (n === "10.0") { n = "1.0"; e += 1; }
    return (vi ? n.replace(".", ",") : n) + ' × 10<tspan class="sup" dy="-4">' + e + '</tspan><tspan dy="4">' + (vi ? "\u00a0lần mỗi giây" : "\u00a0per second") + "</tspan>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = rate(v.pass, v.kelvin) / MELT;
      return { melt: melts(v.pass), say: q < 0.2 ? "two" : q < 8 ? "hump" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", k = rate(v.pass, v.kelvin), y = [], top = 0, i, f, pts;
      for (i = 0; i <= 440; i++) { f = -2200 + 10 * i; y.push(shape(f, k)); top = Math.max(top, y[i]); }
      function px(u) { return 210 + u / 2200 * 190; }
      pts = y.map(function (h, j) { return t.f2(px(-2200 + 10 * j)) + "," + t.f2(FLOOR - HIGH * h / top); });
      function text(x, y0, s, where) { return '<text class="lab" x="' + x + '" y="' + y0 + '" text-anchor="' + where + '">' + s + "</text>"; }
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        [-1250, 1250].map(function (u) { return '<line class="ref" x1="' + t.f2(px(u)) + '" y1="40" x2="' + t.f2(px(u)) + '" y2="' + FLOOR + '"/>'; }).join("") +
        '<line class="axis" x1="20" y1="' + (FLOOR + 3) + '" x2="400" y2="' + (FLOOR + 3) + '"/>' +
        '<polyline class="path" points="' + pts.join(" ") + '"/>' +
        text(20, 16, (vi ? "trao đổi: " : "exchange: ") + many(k, vi), "start") +
        text(t.f2(px(-1250)), FLOOR + 18, vi ? "vị trí 1" : "place 1", "middle") + text(t.f2(px(1250)), FLOOR + 18, vi ? "vị trí 2" : "place 2", "middle") +
        text(210, FLOOR + 18, vi ? "2500 Hz" : "2,500 Hz", "middle") +
        text(210, 242, vi ? "mô hình; mỗi đường được vẽ hết chiều cao" : "model; each curve is drawn to its full height", "middle");
    },
  };
})());
