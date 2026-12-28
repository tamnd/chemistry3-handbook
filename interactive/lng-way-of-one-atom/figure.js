/* E4, Chapter 13: one atom of carbon on the slow wheel, in eight steps, and the time at each place. See figure.yaml. */
chbFigure("lng-way-of-one-atom", (function () {
  var YEARS = [5, 1, 1, 100000, 1, 100000000, 10000000, 1], TOTAL = 110100009;
  var PLACE = [[176, 42], [352, 76], [292, 86], [196, 132], [112, 146], [62, 168], [322, 200], [436, 74]];
  var GREY = "#6B7280", SEA = "#2563EB", CALC = "#0F766E", STONE = "#4B5563", LAND = "#B08968", HOT = "#D97706", HOME = "#6B4423";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink,#1a1a1a))"; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, words, more) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" ' + (more || "") + ">" + words + "</text>"; }
  function sum(n) { var s = 0, k; for (k = 0; k < n; k++) s += YEARS[k]; return s; }
  return {
    view: "0 0 476 360",
    model: function (v) {
      var n = v.step;
      return { here: YEARS[n - 1], since: sum(n), say: "step-" + n };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = v.step, out = '<rect class="bg" x="0" y="0" width="476" height="360"/>', k, p, q, x0 = 24, x1 = 452, share;
      function area(d, hex, op) { return '<path d="' + d + '" fill="' + hex + '" fill-opacity="' + op + '"/>'; }
      out += area("M8 98H270V186H8Z", SEA, 0.2);
      out += area("M244 186L266 156L282 120L300 98L340 88H468V246H420Z", LAND, 0.35);
      out += '<path d="M244 186L266 156L282 120L300 98L340 88H468" fill="none" stroke-width="1.3" style="' + ink("stroke", LAND) + '"/>';
      out += area("M8 186H232L262 194L412 246H366L254 214L232 206H8Z", STONE, 0.4);
      out += area("M8 176H236L268 184L428 246H412L262 194L232 186H8Z", CALC, 0.6);
      out += area("M390 88L410 52H422L444 88Z", HOME, 0.55);
      out += '<line x1="416" y1="88" x2="416" y2="236" stroke-width="2" stroke-dasharray="5 4" style="' + ink("stroke", HOT) + '"/><line x1="416" y1="52" x2="416" y2="88" stroke-width="5" style="' + ink("stroke", HOT) + '"/>';
      out += '<g fill="' + GREY + '" fill-opacity="0.35"><circle cx="420" cy="42" r="7"/><circle cx="430" cy="30" r="10"/><circle cx="312" cy="30" r="14"/><circle cx="330" cy="24" r="17"/><circle cx="350" cy="32" r="13"/></g>';
      out += '<path d="M318 48l-3 12M332 48l-3 12M346 48l-3 12" stroke-width="2" style="' + ink("stroke", SEA) + '"/>';
      out += '<path d="M352 88C336 90 318 92 300 100" fill="none" stroke-width="4" style="' + ink("stroke", SEA) + '"/>';
      p = [];
      for (k = 0; k < n; k++) { p.push(PLACE[k].join(",")); }
      out += '<polyline points="' + p.join(" ") + '" fill="none" stroke-width="1.8" stroke-dasharray="4 4" stroke="' + GREY + '"/>';
      for (k = 0; k < 8; k++) {
        q = k + 1 === n;
        out += '<circle class="bg" cx="' + PLACE[k][0] + '" cy="' + PLACE[k][1] + '" r="' + (q ? 12 : 9) + '"/><circle cx="' + PLACE[k][0] + '" cy="' + PLACE[k][1] + '" r="' + (q ? 12 : 9) + '" stroke-width="' + (q ? 3 : 1.2) + '" fill-opacity="' + (q ? 0.25 : 0) + '" style="' + ink("fill", HOT) + ";" + ink("stroke", q ? HOT : GREY) + '"/>' + text(PLACE[k][0], PLACE[k][1] + 4.5, k + 1, 'text-anchor="middle"');
      }
      out += text(20, 116, vi ? "biển" : "sea") + text(20, 200, vi ? "mảng" : "plate") + text(456, 200, vi ? "đất liền" : "land", 'text-anchor="end"');
      out += text(x0, 276, vi ? "cả vòng: 110 triệu năm" : "the whole round: 110 million years");
      out += '<rect x="' + x0 + '" y="286" width="' + (x1 - x0) + '" height="22" fill="none" stroke="' + GREY + '" stroke-width="1.2"/>';
      share = x0 + (x1 - x0) * sum(n) / TOTAL;
      out += '<rect x="' + x0 + '" y="286" width="' + f1(share - x0) + '" height="22" fill-opacity="0.55" style="' + ink("fill", CALC) + '"/>';
      out += '<path d="M' + f1(share) + ' 312l-6 11h12Z" style="' + ink("fill", HOT) + '"/>';
      return out + text(n < 6 ? x0 : (x0 + x1) / 2, 344, (vi ? "hết bước " : "at the end of step ") + n, 'text-anchor="' + (n < 6 ? "start" : "middle") + '"');
    }
  };
})());
