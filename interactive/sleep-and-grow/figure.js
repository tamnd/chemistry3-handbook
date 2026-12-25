/* M1, chapter 10: six chains with a cap that take turns. See figure.yaml. */
chbFigure("sleep-and-grow", (function () {
  var W = 420, H = 250, BLUE = "#1D4ED8", RED = "#BE123C", GREY = "#6B7280";
  // which chain wakes in each step, and how many units it takes up
  var TURNS = [[2,3],[5,1],[0,2],[3,2],[1,1],[4,3],[5,2],[1,3],[3,1],[0,2],[4,1],[2,1]];
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function after(n) {
    var out = [2, 2, 2, 2, 2, 2];
    TURNS.slice(0, n).forEach(function (a) { out[a[0]] += a[1]; });
    return out;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.max(0, Math.min(12, Math.round(v.n))), list = after(n), a = 0, b = 0;
      list.forEach(function (k) { a += k; b += k * k; });
      return { mean: a / 6, width: 6 * b / (a * a), say: n === 0 ? "start" : n < 5 ? "apart" : n < 12 ? "closer" : "end" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", n = Math.max(0, Math.min(12, Math.round(v.n))), list = after(n), turn = n ? TURNS[n - 1] : [-1, 0];
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      function text(x, y, words, where) { return '<text class="lab" text-anchor="' + (where || "start") + '" x="' + t.f2(x) + '" y="' + t.f2(y) + '">' + words + "</text>"; }
      list.forEach(function (k, i) {
        var y = 26 + 34 * i, end = 30 + 26 * (k + 1), now = turn[0] === i, j;
        out.push('<line x1="30" y1="' + y + '" x2="' + end + '" y2="' + y + '" style="stroke-width:2;' + ink("stroke", GREY) + '"/>');
        out.push('<rect x="23" y="' + (y - 7) + '" width="14" height="14" style="' + ink("fill", GREY) + '"/>');
        for (j = 1; j <= k; j++) out.push('<circle r="8.5" cx="' + (30 + 26 * j) + '" cy="' + y + '" style="' + ink("fill", now && j > k - turn[1] ? RED : BLUE) + '"/>');
        out.push('<rect x="' + (end - 6) + '" y="' + (y - 13) + '" width="12" height="26" style="fill-opacity:.45;stroke-width:1.5;' + ink("fill", GREY) + ";" + ink("stroke", GREY) + '"/>');
        out.push(text(end + 16, y + 5, String(k)));
        if (now) out.push(text(end + 38, y + 5, vi ? "vừa thức, thêm " + turn[1] : "was awake, plus " + turn[1]));
      });
      out.push(text(23, 238, vi ? "khối xám ở cuối mạch: mũ" : "grey block at the end: the cap"));
      return out.join("");
    }
  };
})());
