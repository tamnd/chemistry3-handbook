/* F4, chapter 1: ten old names. One slider picks the name, the other shows it as it was, as in the list of 1787, and as we
   say it today. The two boxes light up when the name tells that part. The words are in OLD. The still twin is
   figs/F4/f4-01-what-an-old-name-tells.py. */
chbFigure("name-turner", (function () {
  var W = 400, H = 190, MARK = "#0F6868", BAND = "#B45309";
  /* old name; 1787; today in English and in Vietnamese; the two parts in both languages; which parts the old name tells */
  var OLD = [
    ["sucre de saturne", "acétite de plomb", "lead(II) acetate", "chì(II) axetat", ["lead", "chì"], ["acetate", "axetat"], [1, 0]],
    ["vitriol de Chypre", "sulfate de cuivre", "copper(II) sulfate", "đồng(II) sunfat", ["copper", "đồng"], ["sulfate", "sunfat"], [0, 0]],
    ["sel d'Epsom", "sulfate de magnésie", "magnesium sulfate", "magie sunfat", ["magnesium", "magie"], ["sulfate", "sunfat"], [0, 0]],
    ["sel de Glauber", "sulfate de soude", "sodium sulfate", "natri sunfat", ["sodium", "natri"], ["sulfate", "sunfat"], [0, 0]],
    ["sel marin", "muriate de soude", "sodium chloride", "natri clorua", ["sodium", "natri"], ["chloride", "clorua"], [0, 0]],
    ["safran de mars", "oxide de fer", "iron oxide", "oxit sắt", ["iron", "sắt"], ["oxygen", "oxi"], [1, 0]],
    ["beurre de zinc", "muriate de zinc sublimé", "zinc chloride", "kẽm clorua", ["zinc", "kẽm"], ["chloride", "clorua"], [1, 0]],
    ["cristaux de lune", "nitrate d'argent", "silver nitrate", "bạc nitrat", ["silver", "bạc"], ["nitrate", "nitrat"], [1, 0]],
    ["huile de vitriol", "acide sulfurique", "sulfuric acid", "axit sunfuric", ["an acid", "axit"], ["sulfur", "lưu huỳnh"], [0, 0]],
    ["lait de chaux", "chaux délayée dans l'eau", "calcium hydroxide in water", "canxi hiđroxit trong nước", ["lime", "vôi"], ["water", "nước"], [1, 0]]
  ];

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="middle">' + s + "</text>"; }
  function part(x, on, words, hex) {
    return '<rect rx="6" x="' + x + '" y="116" width="150" height="34" fill="' + hex + '" fill-opacity="' + (on ? 0.24 : 0) + '" stroke-width="1.4" ' +
      (on ? "" : 'stroke-dasharray="4 3" ') + ink("stroke", hex) + "/>" + text("lab", x + 75, 138, on ? words : "?");
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var r = OLD[v.name - 1], tells = v.window === 1 ? r[6] : [1, 1], n = tells[0] + tells[1];
      return { parts: n, first: tells[0], second: tells[1], say: n === 2 ? "both" : n === 1 ? "one" : "none" };
    },
    draw: function (v, m, t) {
      var r = OLD[v.name - 1], i = t.lang === "vi" ? 1 : 0;
      var when = [["before 1787", "trước 1787"], ["1787", "1787"], ["today", "ngày nay"]][v.window - 1][i];
      var words = v.window === 1 ? r[0] : v.window === 2 ? r[1] : r[2 + i];
      return '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>' +
        text("lab", 200, 24, when) +
        '<rect rx="8" x="50" y="36" width="300" height="46" fill="none" stroke-width="1.6" ' + ink("stroke", "#475569") + "/>" +
        text("lab", 200, 64, words) +
        text("lab", 200, 104, i ? "tên này cho biết" : "the name tells") +
        part(40, m.first, r[4][i], MARK) + part(210, m.second, r[5][i], BAND);
    },
  };
})());
