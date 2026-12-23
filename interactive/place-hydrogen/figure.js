/* I1, chapter 4: the box of hydrogen in one of three places, and the rows of the table that speak for it; the numbers are in
   figure.yaml. The still twin is the figure i1-04-eight-properties. */
chbFigure("place-hydrogen", (function () {
  var W = 420, H = 300, FOR = [1, 1, 2, 2, 2, 3, 3, 3], DARK = ["", "#8A4FBF", "#4C8A1F", "#8A5A00"], SAY = ["", "metal", "halogen", "apart"];
  var EN = ["one outer electron", "a plus one is possible", "one short of a noble gas", "a gas of pairs, H₂", "a salt with sodium, NaH", "1312.0 kJ/mol for its electron",
    "72.8 kJ/mol for an extra one", "electronegativity 2.20"];
  var VI = ["một electron ngoài cùng", "có thể mang điện tích +1", "thiếu một electron so với khí hiếm", "khí gồm các cặp, H₂", "muối với natri, NaH", "1312,0 kJ/mol để lấy electron",
    "72,8 kJ/mol khi nhận thêm", "độ âm điện 2,20"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { rows: FOR.filter(function (k) { return k === v.place; }).length, say: SAY[v.place] };
    },
    draw: function (v, m, t) {
      var words = t.lang === "vi" ? VI : EN, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s = 19, x0 = 36, y0 = 14, g, p;
      function box(col, row, fill, word, ink) {
        out += '<rect x="' + (x0 + s * col) + '" y="' + (y0 + s * row) + '" width="' + s + '" height="' + s + '" fill="' + fill + '" stroke="#8A94A0"/>';
        if (word) out += '<text x="' + (x0 + s * col + s / 2) + '" y="' + (y0 + s * row + 14) + '" font-size="12" text-anchor="middle" fill="' + ink + '">' + word + "</text>";
      }
      for (p = 1; p < 5; p++) for (g = 0; g < 18; g++) {
        if (p < 3 && g > 1 && g < 12) continue;
        var li = p === 1 && g === 0, f = p === 1 && g === 16;
        box(g, p, li ? DARK[1] : f ? DARK[2] : "#EEF1F4", li ? "Li" : f ? "F" : "", "#FFFFFF");
      }
      box(17, 0, "#EEF1F4", "He", "#1F2328");
      box([0, 0, 16, 8][v.place], 0, "#F5C518", "H", "#1F2328");
      words.forEach(function (w, i) {
        var lit = FOR[i] === v.place, y = 124 + 21 * i;
        out += '<rect x="60" y="' + y + '" width="300" height="19" rx="4" fill="' + (lit ? DARK[v.place] : "none") + '" stroke="#8A94A0"/>';
        out += '<text class="lab" x="70" y="' + (y + 14) + '"' + (lit ? ' style="fill:#fff"' : "") + ">" + w + "</text>";
      });
      return out;
    },
  };
})());
