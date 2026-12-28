/* E3, chapter 3: a hard fat in oil, warmed. The crystals on the left and the share of solid on the right; see figure.yaml. */
chbFigure("warm-the-fat", (function () {
  var W = 460, H = 262, BX = 12, BY = 34, B = 178, X0 = 248, X1 = 448, Y0 = 212, Y1 = 34, FAT = "#FDE68A", CRYSTAL = "#92600A", LINE = "#B45309";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function hold(c) { return Math.min(1, Math.exp(-120000 / 8.314 * (1 / (c + 273.15) - 1 / 313.15))); }
  function solid(c, h) { var x = hold(c); return x >= 1 ? 0 : Math.max(0, (h - x) / (1 - x)); }
  function u(c) { return X0 + c / 50 * (X1 - X0); }
  function w(s) { return Y0 - s * (Y0 - Y1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  // 100 fixed places in a shuffled order, one plate for each percent of solid
  var PLATES = (function () {
    var seed = 7, list = [], k;
    function next() { seed = (seed * 16807) % 2147483647; return seed / 2147483647; }
    for (k = 0; k < 100; k++) list.push({ x: BX + 13 + (k % 10) * 16.9 + 5 * (next() - 0.5), y: BY + 13 + Math.floor(k / 10) * 16.9 + 5 * (next() - 0.5), a: 180 * next(), o: next() });
    return list.sort(function (p, q) { return p.o - q.o; });
  })();
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h = v.hard / 100, s = solid(v.temp, h);
      return { solid: 100 * s, last: 1 / (1 / 313.15 - 8.314 * Math.log(h) / 120000) - 273.15, say: s <= 0 ? "clear" : s < 0.1 ? "few" : s < 0.35 ? "net" : "dense" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", h = v.hard / 100, k, d = "", n = Math.round(m.solid);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/><rect x="' + BX + '" y="' + BY + '" width="' + B + '" height="' + B + '" rx="4" fill="' + FAT + '"/>';
      for (k = 0; k < n; k++) {
        var p = PLATES[k];
        out += '<rect x="' + (p.x - 10).toFixed(1) + '" y="' + (p.y - 2.2).toFixed(1) + '" width="20" height="4.4" rx="1" transform="rotate(' + p.a.toFixed(0) + " " + p.x.toFixed(1) + " " + p.y.toFixed(1) + ')" fill="' + CRYSTAL + '"/>';
      }
      out += text(BX + B / 2, 22, vi ? "tinh thể trong dầu" : "crystals in oil");
      out += '<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + (Y1 - 4) + '"/>';
      for (k = 0; k <= 50; k += 10) out += '<line class="axis" x1="' + u(k) + '" y1="' + Y0 + '" x2="' + u(k) + '" y2="' + (Y0 + 5) + '"/>' + text(u(k), Y0 + 19, t.num(k, 0));
      for (k = 0; k <= 100; k += 25) out += '<line class="axis" x1="' + (X0 - 4) + '" y1="' + w(k / 100) + '" x2="' + X0 + '" y2="' + w(k / 100) + '"/>' + text(X0 - 8, w(k / 100) + 4, t.num(k, 0), "end");
      out += text((X0 + X1) / 2, 254, vi ? "nhiệt độ, °C" : "temperature, °C") + text((X0 + X1) / 2, 22, vi ? "phần rắn, %" : "solid share, %");
      for (k = 0; k <= 200; k++) d += (k ? "L" : "M") + u(k / 4).toFixed(1) + " " + w(solid(k / 4, h)).toFixed(1);
      out += '<path d="' + d + '" fill="none" stroke-width="2.6" ' + ink("stroke", LINE) + "/>";
      out += '<circle cx="' + u(v.temp).toFixed(1) + '" cy="' + w(m.solid / 100).toFixed(1) + '" r="6" ' + ink("fill", LINE) + "/>";
      return out;
    },
  };
})());
