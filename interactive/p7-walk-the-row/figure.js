/* P7, chapter 9: the row of boxes beside a metal that eats everything, step by step. See figure.yaml. */
chbFigure("p7-walk-the-row", (function () {
  var CATION = "#BE123C", ANION = "#1D4ED8", GREY = "#6B7280", INK = "#111827", PARTNER = "#86198F", CURVE = "#0F6868";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function middle(x, y, words, hex) { return text(x, y, words, 'text-anchor="middle"', hex); }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function box(x, y, w, h, hex, full) { return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(0, h)) + '" fill="' + (full ? hex : "none") + '" fill-opacity="0.75" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>'; }
  /* the error function by its series; good to ten digits for all values used here */
  function erf(x) { var a = x, s = x, k; if (x > 5) return 1; for (k = 1; k < 120; k++) { a = a * 2 * x * x / (2 * k + 1); s += a; } return 2 / Math.sqrt(Math.PI) * Math.exp(-x * x) * s; }
  function row(n, stay) {
    var a = [0], b, k, i; for (k = 1; k <= 60; k++) a.push(1);
    for (i = 0; i < n; i++) { b = [0]; for (k = 1; k < 60; k++) b.push(stay * a[k] + (1 - stay) * (a[k - 1] + a[k + 1]) / 2); b.push(1); a = b; }
    return a;
  }
  function Y(v) { return 205 - 145 * v; }
  return {
    view: "0 0 476 250",
    model: function (v) {
      var a = row(v.n, v.stay), k = 1; while (a[k] < 0.5) k++;
      return { row: a, first: a[1], half: k - 1 + (0.5 - a[k - 1]) / (a[k] - a[k - 1]), law: 0.9538725524 * Math.sqrt(v.n * (1 - v.stay) / 2), say: v.n < 0.5 ? "start" : v.stay > 0.1 ? "lazy" : "walk" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="476" height="250"/>', k, pts = [], spread = Math.sqrt(2 * v.n * (1 - v.stay)), x;
      [0, 0.5, 1].forEach(function (q) { out += '<line class="grid" x1="60" y1="' + Y(q) + '" x2="440" y2="' + Y(q) + '"/>' + text(35, Y(q) + 4, t.num(q, 1), 'text-anchor="end"'); });
      out += '<rect x="41" y="55" width="19" height="150" style="' + ink("fill", GREY) + '"/>';
      for (k = 1; k <= 20; k++) out += box(41 + 19 * k, Y(m.row[k]), 19, 205 - Y(m.row[k]), PARTNER, true);
      for (k = 0; k <= 200; k++) { x = k / 10; pts.push([50.5 + 19 * x, Y(v.n < 0.5 ? (k ? 1 : 0) : erf(x / spread))]); }
      if (v.n > 0.5) out += path(pts, INK, 2.2);
      [1, 5, 10, 15, 20].forEach(function (q) { out += middle(50.5 + 19 * q, 221, t.num(q, 0)); });
      return out + '<line class="axis" x1="41" y1="205" x2="440" y2="205"/>' + text(8, 13, vi ? "phần còn lại trong hộp" : "part left in the box") + text(440, 13, vi ? "đường cong: định luật chính xác" : "curve: the exact law", 'text-anchor="end"') +
        text(8, 243, vi ? "kim loại" : "metal") + text(440, 243, vi ? "số thứ tự của hộp" : "number of the box", 'text-anchor="end"') + middle(240, 41, vi ? "sau " + t.num(v.n, 0) + " bước" : "after " + t.num(v.n, 0) + (v.n === 1 ? " step" : " steps"));
    }
  };
})());
