/* P3, chapter 9: a border between two phases that starts at one place and turns with the changes of entropy and volume. See figure.yaml. */
chbFigure("p3-line-slope", (function () {
  var LOW = "#1D4ED8", HIGH = "#B45309";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more, hex) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + words + "</text>"; }
  function way(pts) { return pts.map(function (p) { return f1(p[0]) + "," + f1(p[1]); }).join(" "); }
  function path(pts, hex, width, more) { return '<polyline points="' + way(pts) + '" fill="none" stroke-width="' + width + '" ' + (more || "") + ' style="' + ink("stroke", hex) + '"/>'; }
  function area(pts, hex, opacity) { return '<polygon points="' + way(pts) + '" fill="' + hex + '" fill-opacity="' + opacity + '"/>'; }
  function dot(p, r, hex) { return '<circle cx="' + f1(p[0]) + '" cy="' + f1(p[1]) + '" r="' + r + '" style="' + ink("fill", hex) + '"/>'; }
  /* a frame: box in pixels, ranges and ticks [value, words] */
  function frame(l, r, t, b, xr, yr, xt, yt) {
    var g = { x: function (v) { return l + (r - l) * (v - xr[0]) / (xr[1] - xr[0]); }, y: function (v) { return b - (b - t) * (v - yr[0]) / (yr[1] - yr[0]); } }, out = "";
    yt.forEach(function (k) { out += '<line class="grid" x1="' + l + '" y1="' + f1(g.y(k[0])) + '" x2="' + r + '" y2="' + f1(g.y(k[0])) + '"/>' + text(l - 5, g.y(k[0]) + 4, k[1], 'text-anchor="end"'); });
    xt.forEach(function (k) { out += '<line class="axis" x1="' + f1(g.x(k[0])) + '" y1="' + b + '" x2="' + f1(g.x(k[0])) + '" y2="' + (b + 4) + '"/>' + text(g.x(k[0]), b + 16, k[1], 'text-anchor="middle"'); });
    g.at = function (p) { return [g.x(p[0]), g.y(p[1])]; };
    g.out = out + '<line class="axis" x1="' + l + '" y1="' + b + '" x2="' + r + '" y2="' + b + '"/><line class="axis" x1="' + l + '" y1="' + b + '" x2="' + l + '" y2="' + t + '"/>';
    return g;
  }
  return {
    view: "0 0 476 250",
    model: function (v) { return { one: 0.101325 * v.v / v.s, ten: 10 * v.v / v.s, say: Math.abs(v.v) < 1e-9 ? "same" : v.v < 0 ? "left" : "right" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", g = frame(46, 300, 26, 208, [-6, 6], [0, 15], [[-6, "−6"], [-4, "−4"], [-2, "−2"], [0, "0"], [2, "2"], [4, "4"], [6, "6"]], [[0, "0"], [5, "5"], [10, "10"], [15, "15"]]);
      var k = v.v / v.s, top = Math.min(15, Math.abs(k) < 1e-9 ? 15 : 6 / Math.abs(k)), end = [k * top, top];
      var cold = vi ? "phía lạnh" : "cold side", warm = vi ? "phía nóng" : "warm side", corner = k > 0 ? [6, 15] : [-6, 15];
      var left = [[-6, 0], [0, 0], end], right = [[6, 0], [0, 0], end];
      if (top < 15) { (k > 0 ? left : right).push(corner); }
      left.push([-6, 15]); right.push([6, 15]);
      if (top < 15) { if (k > 0) right = [[6, 0], [0, 0], end]; else left = [[-6, 0], [0, 0], end]; }
      function bar(x, h, hex, words) { return '<rect x="' + x + '" y="' + f1(208 - h) + '" width="44" height="' + f1(h) + '" fill="' + hex + '" fill-opacity="0.3" stroke-width="1.4" style="' + ink("stroke", hex) + '"/>' + text(x + 22, 224, words, 'text-anchor="middle"', hex); }
      return '<rect class="bg" x="0" y="0" width="476" height="250"/>' + area(left.map(g.at), LOW, 0.16) + area(right.map(g.at), HIGH, 0.16) + g.out + path([g.at([0, 0]), g.at(end)], "#111827", 3) + dot(g.at([0, 0]), 4.5, "#111827") +
        text(52, 200, cold, "", LOW) + text(294, 200, warm, 'text-anchor="end"', HIGH) + bar(346, 100, LOW, cold) + bar(412, 100 + 4 * v.v, HIGH, warm) +
        text(8, 13, vi ? "thêm áp suất, MPa" : "change of pressure in MPa") + text(173, 246, vi ? "thay đổi nhiệt độ, K" : "change of temperature in K", 'text-anchor="middle"') +
        text(401, 13, vi ? "chỗ của một mol" : "room of one mole", 'text-anchor="middle"') + text(401, 246, vi ? "một bên 25 cm³" : "cold side: 25 cm³", 'text-anchor="middle"');
    }
  };
})());
