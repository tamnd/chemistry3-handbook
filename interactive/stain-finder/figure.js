/* E1, chapter 9: pick a stain and the ground under it, and the way through the tree lights up. The answers are those of the text and
   of the still twin figs/E1/e1-09-which-bottle.py. See figure.yaml. */
chbFigure("stain-finder", (function () {
  var W = 420, H = 236, GOOD = "#0F6868", BAD = "#BE123C", GREY = "#5A6470", BLUE = "#1D4ED8";
  var WORDS = {
    en: { dirt: ["stone", "rust", "fat", "colour", "germs"], ground: ["glass, steel", "marble", "white cloth", "dyed cloth", "not known"],
      take: ["an acid", "a chelator", "dish soap", "a bleach", "clean, then disinfect"], one: "1. What kind of dirt is it?", two: "2. What is under it?",
      three: "3. What does the label say?", kill: "a disinfectant", soap: "water, dish soap, a cloth" },
    vi: { dirt: ["đá vôi", "gỉ sắt", "dầu mỡ", "màu", "vi khuẩn"], ground: ["kính, thép", "đá hoa", "vải trắng", "vải màu", "chưa biết"],
      take: ["acid", "chất tạo chelate", "nước rửa bát", "thuốc tẩy", "lau sạch, rồi khử khuẩn"], one: "1. Vết bẩn loại gì?", two: "2. Bên dưới là gì?",
      three: "3. Nhãn ghi gì?", kill: "thuốc khử khuẩn", soap: "nước, nước rửa bát, khăn" },
  };
  /* The answer for each dirt (row) on each ground (column). */
  var SAY = [["acid", "marble", "crust", "crust", "unknown"], ["holder", "marble", "cloth", "cloth", "unknown"], ["soap", "soap", "soap", "soap", "soap"],
    ["ontop", "stone", "bleach", "both", "unknown"], ["germs", "stone", "wash", "wash", "unknown"]];
  var NO = { ontop: 1, marble: 1, both: 1, stone: 1, unknown: 1 };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function text(x, y, s, anchor) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function chip(x, y, w, s, hex, on) {
    return '<rect x="' + x + '" y="' + y + '" width="' + w + '" height="26" rx="6" stroke-width="' + (on ? 2.4 : 0.8) + '" style="' + ink("fill", hex, on ? 30 : 5) + ";" + ink("stroke", hex) + '"/>' +
      text(x + w / 2, y + 18, s);
  }
  function line(x1, y1, x2, y2) { return '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke-width="2" style="' + ink("stroke", BLUE) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var say = SAY[v.dirt - 1][v.ground - 1];
      return { fits: NO[say] ? 0 : 1, say: say };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      var a = 9 + 82 * (v.dirt - 1) + 37, b = 9 + 82 * (v.ground - 1) + 37;
      out.push(line(a, 50, b, 98), line(b, 124, m.fits ? 210 : 107, 160));
      out.push(text(9, 16, words.one, "start"));
      for (k = 0; k < 5; k++) out.push(chip(9 + 82 * k, 24, 74, words.dirt[k], BLUE, k === v.dirt - 1));
      out.push(text(9, 90, words.two, "start"));
      for (k = 0; k < 5; k++) out.push(chip(9 + 82 * k, 98, 74, words.ground[k], GREY, k === v.ground - 1));
      out.push(text(9, 156, words.three, "start"));
      if (m.fits) out.push(chip(90, 164, 240, words.take[v.dirt - 1] + " ✓", GOOD, true));
      else out.push(chip(9, 164, 196, words.soap + " ✓", GOOD, true), chip(215, 164, 196, (v.dirt === 5 ? words.kill : words.take[v.dirt - 1]) + " ✗", BAD, true));
      return out.join("");
    },
  };
})());
