/* T1, chapter 4: the dry chimney gas of methane as a hundred marks, for more or less air; see figure.yaml. */
chbFigure("rxb-air-slider", (function () {
  var W = 470, H = 262, NAMES = [["nitrogen", "nitơ"], ["oxygen", "oxygen"], ["carbon dioxide", "carbon dioxide"], ["carbon monoxide", "carbon monoxide"]];
  var COLOUR = ["#465B73", "#9D174D", "#374151", "#B45309"];
  function gas(e) {
    var n2 = 2 * (1 + e) * 79 / 21, o2 = Math.max(0, 2 * e), co = Math.max(0, -4 * e), co2 = 1 - co, all = n2 + o2 + co + co2;
    return [n2, o2, co2, co].map(function (n) { return 100 * n / all; });
  }
  /* A hundred marks: the whole parts first, then the largest rests. */
  function marks(p) {
    var n = p.map(Math.floor), rest = p.map(function (q, k) { return [q - Math.floor(q), k]; }).sort(function (a, b) { return b[0] - a[0] || a[1] - b[1]; });
    var miss = 100 - n.reduce(function (a, b) { return a + b; }, 0), k;
    for (k = 0; k < miss; k++) n[rest[k][1]] += 1;
    return n;
  }
  function mark(k, x, y) {
    var c = COLOUR[k];
    if (k === 0) return '<circle cx="' + x + '" cy="' + y + '" r="5" fill="' + c + '" fill-opacity="0.12" stroke="' + c + '" stroke-width="1"/>';
    if (k === 1) return '<circle cx="' + x + '" cy="' + y + '" r="6" fill="' + c + '"/>';
    if (k === 2) return '<rect x="' + (x - 5) + '" y="' + (y - 5) + '" width="10" height="10" fill="' + c + '" stroke="#9CA3AF" stroke-width="1"/>';
    return '<path d="M' + x + " " + (y - 7) + "l7 12h-14z\" fill=\"" + c + '"/>';
  }
  function text(x, y, s, side, cls) { return '<text class="' + (cls || "lab") + '" x="' + x + '" y="' + y + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var p = gas(v.e / 100);
      return { o2: p[1], co2: p[2], co: p[3], say: v.e < 0 ? "poison" : v.e === 0 ? "exact" : v.e <= 30 ? "usual" : "much" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", p = gas(v.e / 100), n = marks(p), out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', kinds = [], i;
      n.forEach(function (count, k) { for (i = 0; i < count; i++) kinds.push(k); });
      out += '<rect class="axis" x="14" y="34" width="196" height="196" style="fill:none;stroke-width:1.4"/>';
      /* 37 has no common part with 100, so each place is used once and the kinds are mixed. */
      kinds.forEach(function (k, j) { var q = 37 * j % 100; out += mark(k, 24 + 19.5 * (q % 10), 44 + 19.5 * Math.floor(q / 10)); });
      out += text(112, 24, vi ? "một trăm phần khí khô trong ống khói" : "a hundred parts of the dry gas");
      NAMES.forEach(function (name, k) {
        var y = 62 + 26 * k;
        if (k === 3 && !(p[3] > 0)) return;
        out += mark(k, 236, y - 4) + text(250, y, name[vi ? 1 : 0], "start") + text(400, y, t.num(p[k], 1) + (vi ? "%" : " %"), "end");
      });
      out += '<rect class="axis" x="228" y="176" width="100" height="16" style="fill:#1F6FB8;fill-opacity:0.25;stroke-width:1"/>';
      if (v.e > 0) out += '<rect class="axis" x="328" y="176" width="' + v.e + '" height="16" style="fill:#1F6FB8;fill-opacity:0.55;stroke-width:1"/>';
      if (v.e < 0) out += '<rect class="axis" x="' + (328 + v.e) + '" y="176" width="' + -v.e + '" height="16" style="fill:#B45309;fill-opacity:0.7;stroke-width:1"/>';
      out += text(228, 168, vi ? "không khí đi vào" : "the air that goes in", "start");
      out += text(228, 208, vi ? "cần thiết" : "needed", "start", "num");
      if (v.e) out += text(334, 208, v.e > 0 ? (vi ? "dư " + v.e + "%" : v.e + " % more") : (vi ? "thiếu " + -v.e + "%" : -v.e + " % missing"), "start", "num");
      return out;
    },
  };
})());
