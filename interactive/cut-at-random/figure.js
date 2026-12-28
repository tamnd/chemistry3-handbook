/* M1, chapter 14: ten chains of forty beads and cuts at places drawn by lot. See figure.yaml. */
chbFigure("cut-at-random", (function () {
  var W = 420, H = 244, STEP = 9.1, INKS = ["#1D4ED8", "#B45309", "#0F766E", "#BE123C"], RED = "#BE123C";
  // the cuts in the order of the lots: the number of the chain and the number of beads before the cut
  var LOTS = [[7,2],[8,22],[6,31],[5,28],[1,35],[1,21],[8,3],[9,33],[1,15],[5,11],[3,37],[5,30],[8,13],[3,3],[8,4],[6,16],[5,23],[6,4],[4,32],[0,25],[5,8],[4,3],[7,4],[7,10],[0,34],[1,18],[0,33],[0,1],[3,39],[0,15],[6,25],[7,14],[9,29],[8,32],[2,26],[2,3],[0,35],[3,29],[0,32],[6,10]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function count(v) { return Math.max(0, Math.min(40, Math.round(v.n))); }
  function rows(n) {
    var out = [];
    for (var i = 0; i < 10; i++) {
      var at = LOTS.slice(0, n).filter(function (c) { return c[0] === i; }).map(function (c) { return c[1]; }).sort(function (a, b) { return a - b; });
      at = [0].concat(at, [40]);
      out.push(at.slice(1).map(function (b, j) { return b - at[j]; }));
    }
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = count(v), sum = 0, all = [].concat.apply([], rows(n));
      all.forEach(function (k) { sum += k * k; });
      return { pieces: all.length, mean: 400 / all.length, width: sum * all.length / 160000, say: n === 0 ? "none" : n < 10 ? "few" : n === 10 ? "one" : "many" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "middle") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      out.push(text(414, 18, t.lang === "vi" ? "số mảnh" : "pieces", "end"));
      rows(count(v)).forEach(function (parts, i) {
        var y = 34 + 21.5 * i, k = 0;
        parts.forEach(function (n, j) {
          var x = 14 + STEP * k, hue = INKS[j % 4];
          if (n > 1) out.push('<line class="line" x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(x + STEP * (n - 1)) + '" y2="' + t.f2(y) + '" style="stroke-width:1.2"/>');
          for (var b = 0; b < n; b++) out.push('<circle cx="' + t.f2(x + STEP * b) + '" cy="' + t.f2(y) + '" r="3.3" style="stroke:none;' + ink("fill", hue) + '"/>');
          k += n;
          if (j < parts.length - 1) out.push('<line x1="' + t.f2(14 + STEP * (k - 0.5) - 1.5) + '" y1="' + t.f2(y + 8) + '" x2="' + t.f2(14 + STEP * (k - 0.5) + 1.5) + '" y2="' + t.f2(y - 8) + '" style="stroke-width:1.8;' + ink("stroke", RED) + '"/>');
        });
        out.push(text(400, y + 5, String(parts.length)));
      });
      return out.join("");
    }
  };
})());
