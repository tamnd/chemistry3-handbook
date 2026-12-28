/* P10, chapter 8: a trace of barium and a growing amount of plain barium. The still picture is figs/P10/p10-08-carrier.py, p10-08-a-crowd-takes-it-along. */
chbFigure("a-crowd-takes-it-along", (function () {
  var W = 420, H = 268, LIMIT = 1.1e-8 * 0.010, MOLAR = 137.33, HOT = "#C2410C", GREY = "#6B7280";
  var WORDS = { en: ["share in the solid", "plain barium", "marked barium", "clear water"], vi: ["phần nằm trong chất rắn", "barium thường", "barium đánh dấu", "nước trong"] };

  function solid(p) { return Math.max(0, 1 - LIMIT * MOLAR / Math.pow(10, p)); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var part = 100 * solid(v.p);
      return { plain: part, marked: part, say: part === 0 ? "clear" : v.p < -4 ? "unseen" : "crowd" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, i, j, x, y, n = 0;
      var rows = m.plain === 0 ? 0 : Math.max(1, Math.min(6, Math.round(v.p + 8))), hot = Math.round(4 * m.marked / 100);
      var places = [[60, 40], [340, 62], [180, 88], [290, 34]], plain = [[110, 78], [226, 60], [296, 88], [390, 38], [30, 90], [150, 28]];
      function ball(a, b, marked) { out.push('<circle cx="' + a + '" cy="' + b + '" r="7.6" fill="' + (marked ? HOT : "#B4BAC4") + '" stroke="' + (marked ? HOT : GREY) + '" stroke-width="1"/>'); }
      function square(a, b) { out.push('<path d="M' + (a - 6) + " " + b + "l6 -6l6 6l-6 6z" + '" fill="#F2D675" stroke="#A16207" stroke-width="0.8"/>'); }
      function bar(top, part, hex, name) {
        out.push('<text class="lab" x="10" y="' + (top + 12) + '">' + name + '</text><rect x="150" y="' + top + '" width="200" height="14" fill="none" stroke="' + GREY + '" stroke-width="1"/><rect x="150" y="' + top + '" width="' + t.f2(2 * part) + '" height="14" fill="' + hex + '"/><text class="lab" x="410" y="' + (top + 12) + '" text-anchor="end">' + t.num(part, 0) + " %</text>");
      }
      out.push('<rect x="10" y="8" width="400" height="194" fill="#E3F0FA" stroke="#1F2328" stroke-width="1.2"/>');
      for (j = 0; j < rows; j++) for (i = 0; i < 21; i++) {
        x = 30 + 18 * i;
        y = 191 - 16 * j;
        if ((i + j) % 2) square(x, y); else { ball(x, y, n < 4 * hot && n % 4 === 1); n++; }
      }
      for (k = 0; k < 4 - hot; k++) ball(places[k][0], places[k][1], true);
      for (k = 0; k < (v.p < -8.5 ? 2 : 5); k++) ball(plain[k][0], plain[k][1], false);
      for (k = 0; k < 6; k++) square(84 + 58 * k, 34 + 24 * (k % 3));
      if (!rows) out.push('<text x="210" y="190" text-anchor="middle" font-size="13" fill="#374151">' + words[3] + "</text>");
      out.push('<text class="lab" x="150" y="218">' + words[0] + "</text>");
      bar(224, m.plain, "#9CA3AF", words[1]);
      bar(244, m.marked, HOT, words[2]);
      return out.join("");
    },
  };
})());
