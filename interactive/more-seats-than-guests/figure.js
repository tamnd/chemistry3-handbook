/* P10, chapter 8: ions and the seats on a wall. The still picture is figs/P10/p10-08-walls.py, p10-08-more-seats-than-guests. */
chbFigure("more-seats-than-guests", (function () {
  var W = 420, H = 268, SEATS = 2.45e16, HOT = "#C2410C", BLUE = "#1D4ED8", GREY = "#6B7280";
  var WORDS = { en: ["water", "glass", "ions on the wall", "seats taken"], vi: ["nước", "thủy tinh", "phần ion bám trên thành", "phần chỗ đã có ion"] };

  function free(n) {
    var b = n - 2 * SEATS, root = Math.sqrt(b * b + 4 * n * SEATS);
    return b < 0 ? 2 * n * SEATS / (root - b) : (b + root) / 2;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(10, v.p), f = free(n), share = f / (f + SEATS);
      return { wall: 100 * SEATS * share / n, taken: 100 * share, say: v.p < 15.5 ? "trace" : v.p <= 17 ? "between" : "gram" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, seed = 7;
      var sit = Math.max(1, Math.round(12 * m.taken / 100)), swim = Math.min(44, Math.max(1, Math.round(12 * free(Math.pow(10, v.p)) / SEATS))), path = "M10 160";
      function random() { seed = (seed * 1103515245 + 12345) % 2147483648; return seed / 2147483648; }
      function bar(top, part, hex, name) {
        out.push('<text class="lab" x="10" y="' + (top + 12) + '">' + name + '</text><rect x="210" y="' + top + '" width="150" height="15" fill="none" stroke="' + GREY + '" stroke-width="1"/><rect x="210" y="' + top + '" width="' + t.f2(150 * part / 100) + '" height="15" fill="' + hex + '"/><text class="lab" x="410" y="' + (top + 12) + '" text-anchor="end">' + t.num(part, part < 10 ? 1 : 0) + " %</text>");
      }
      out.push('<rect x="10" y="8" width="400" height="152" fill="#E3F0FA"/><rect x="10" y="160" width="400" height="26" fill="#C9D3DC"/>');
      for (k = 0; k < 12; k++) {
        x = 10 + 400 * (k + 0.5) / 12;
        out.push('<path d="M' + t.f2(x - 9) + ' 160a9 9 0 0 0 18 0z" fill="#E3F0FA"/>');
        path += "L" + t.f2(x - 9) + " 160a9 9 0 0 0 18 0";
      }
      out.push('<path d="' + path + 'L410 160" fill="none" stroke="#1F2328" stroke-width="1.4"/>');
      for (k = 0; k < sit; k++) {
        x = 10 + 400 * ((k * 5 + 3) % 12 + 0.5) / 12;
        out.push('<circle cx="' + t.f2(x) + '" cy="160" r="8.4" fill="' + HOT + '"/>');
      }
      for (k = 0; k < swim; k++) {
        x = 24 + 36 * (k * 7 % 11) + 14 * random();
        y = 38 + 28 * (k * 3 % 4) + 12 * random();
        out.push('<circle cx="' + t.f2(x) + '" cy="' + t.f2(y) + '" r="8.4" fill="' + HOT + '"/>');
      }
      out.push('<text x="404" y="22" text-anchor="end" font-size="12" fill="#374151">' + words[0] + '</text><text x="404" y="181" text-anchor="end" font-size="12" fill="#374151">' + words[1] + "</text>");
      bar(200, m.wall, HOT, words[2]);
      bar(228, m.taken, BLUE, words[3]);
      return out.join("");
    },
  };
})());
