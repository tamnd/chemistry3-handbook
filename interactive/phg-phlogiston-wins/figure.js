/* F6, chapter 4: eight tiles, turned one by one. See figure.yaml. */
chbFigure("phg-phlogiston-wins", (function () {
  var W = 460, H = 262, X = [6, 98, 262], WIDE = [88, 160, 192], TOP = 26, ROW = 25, GREY = "#6B7280", BLUE = "#1D4ED8", ORANGE = "#B45309";
  var TILE = {
    en: [["the log", "It leaves the wood.", "Fire drives out what can fly."], ["the charcoal", "It leaves the coal.", "Coal is dried smoke."],
      ["the candle", "It has filled the air.", "Closed air loses its spring."], ["the mouse", "It has filled the air.", "Bad vapours kill it."],
      ["the mint", "It goes into the plant.", "Green things sweeten air."], ["the calx", "It leaves the metal.", "Parts of fire stick to it."],
      ["the ore", "It comes into the earth.", "Coal keeps heat together."], ["the sulfur", "It goes out and comes in.", "Sulfur hides in the acid."]],
    vi: [["khúc gỗ", "Nó rời khỏi gỗ.", "Lửa đuổi thứ dễ bay đi."], ["than củi", "Nó rời khỏi than.", "Than là khói khô."],
      ["ngọn nến", "Nó đã làm đầy không khí.", "Khí bị nhốt mất sức đàn hồi."], ["con chuột", "Nó đã làm đầy không khí.", "Hơi độc giết chuột."],
      ["cây bạc hà", "Nó đi vào cây.", "Cây xanh làm khí trong lành."], ["tro kim loại", "Nó rời khỏi kim loại.", "Hạt lửa dính vào."],
      ["quặng", "Nó đi vào đất.", "Than giữ nhiệt lại."], ["lưu huỳnh", "Nó đi ra rồi đi vào.", "Lưu huỳnh trốn trong axit."]]
  };

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { one: Math.min(1, v.turned), many: v.turned, say: "s" + v.turned }; },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      function words(p, q, text, more) { out.push('<text class="lab" x="' + t.f2(p) + '" y="' + t.f2(q) + '" ' + (more || "") + ">" + text + "</text>"); }
      words(X[1] + 8, 17, vi ? "có phlogiston" : "with phlogiston", 'font-weight="bold" ' + ink("fill", BLUE));
      words(X[2] + 8, 17, vi ? "không có nó" : "without it", 'font-weight="bold" ' + ink("fill", ORANGE));
      TILE[vi ? "vi" : "en"].forEach(function (tile, k) {
        var y = TOP + ROW * k;
        [GREY, BLUE, ORANGE].forEach(function (hex, i) {
          var open = i === 0 || k < v.turned;
          out.push('<rect x="' + X[i] + '" y="' + y + '" width="' + WIDE[i] + '" height="21" rx="3" stroke-width="' + (open ? 1.1 : 0.7) + '" fill="none" ' + (open ? ink("stroke", hex) : 'stroke="' + GREY + '" stroke-dasharray="3 3"') + "/>");
          if (open) words(X[i] + 8, y + 15, tile[i]);
          else words(X[i] + WIDE[i] / 2, y + 15, "?", 'text-anchor="middle" ' + ink("fill", GREY));
        });
      });
      words(X[1] + 8, H - 14, (vi ? "ý tưởng: " : "ideas: ") + m.one, 'font-weight="bold" ' + ink("fill", BLUE));
      words(X[2] + 8, H - 14, (vi ? "ý tưởng: " : "ideas: ") + m.many, 'font-weight="bold" ' + ink("fill", ORANGE));
      return out.join("");
    },
  };
})());
