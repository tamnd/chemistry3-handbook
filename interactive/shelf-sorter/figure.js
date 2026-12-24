/* F2, chapter 13: seven bottles on five numbered places. The reader gives each bottle a place; two bottles that must part light up as long as
   they share one, joined by a line. The rule is the table fig:was-matrix; acetic acid may join acetone. See figure.yaml. */
chbFigure("shelf-sorter", (function () {
  var W = 400, H = 250, HOT = "#B5441A", INK = "#5A6470", GOOD = "#0F6868";
  var KEYS = ["acetic", "acetone", "ammonia", "copper", "peroxide", "nitric", "salt"];
  var LINE = ["acetic", "burns", "base", "salt", "oxidizer", "nitric", "salt"];
  var COLOUR = { acetic: "#8A6D00", burns: "#B3471B", base: "#0F6868", salt: "#5B3E8C", oxidizer: "#A12A5E", nitric: "#8A6D00" };
  var WORDS = {
    en: [["acetic", "acid"], ["acetone"], ["ammonia", "solution"], ["copper", "sulfate"], ["hydrogen", "peroxide"], ["nitric", "acid"], ["sodium", "chloride"]],
    vi: [["acetic", "acid"], ["acetone"], ["dung dịch", "ammonia"], ["copper", "sulfate"], ["hydrogen", "peroxide"], ["nitric", "acid"], ["sodium", "chloride"]],
  };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function together(a, b) { return a === b || (a === "acetic" && b === "burns") || (a === "burns" && b === "acetic"); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var bad = [], used = {}, places = 0, i, j;
      for (i = 0; i < KEYS.length; i++) {
        if (!used[v[KEYS[i]]]) { used[v[KEYS[i]]] = true; places += 1; }
        for (j = i + 1; j < KEYS.length; j++) if (v[KEYS[i]] === v[KEYS[j]] && !together(LINE[i], LINE[j])) bad.push([i, j]);
      }
      return { bad: bad, pairs: bad.length, places: places, say: bad.length === 0 ? "good" : bad.length < 3 ? "near" : "many" };
    },
    draw: function (v, m, t) {
      var names = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], lit = {}, left = 30, step = 52, row = 47, i, x, y;
      m.bad.forEach(function (p) { lit[p[0]] = lit[p[1]] = true; });
      for (i = 1; i <= 5; i++) {
        y = 6 + row * i;
        out.push('<line x1="' + left + '" x2="394" y1="' + y + '" y2="' + y + '" stroke-width="3" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="14" y="' + (y - 12) + '" text-anchor="middle">' + i + "</text>");
      }
      m.bad.forEach(function (p) {
        y = 6 + row * v[KEYS[p[0]]] - 38;
        var a = left + step * (p[0] + 0.5), b = left + step * (p[1] + 0.5);
        out.push('<path d="M' + a + " " + (y + 4) + "V" + y + "H" + b + "V" + (y + 4) + '" fill="none" stroke-width="2" style="' + ink("stroke", HOT) + '"/>');
      });
      for (i = 0; i < KEYS.length; i++) {
        x = left + step * (i + 0.5); y = 6 + row * v[KEYS[i]];
        out.push('<rect x="' + (x - 7) + '" y="' + (y - 35) + '" width="14" height="6" style="' + ink("fill", INK) + '"/>');
        out.push('<rect x="' + (x - 23.5) + '" y="' + (y - 29) + '" width="47" height="27" rx="3" stroke-width="' + (lit[i] ? 3 : 1.4) + '" style="' + ink("fill", COLOUR[LINE[i]], 18) + ";" + ink("stroke", lit[i] ? HOT : GOOD) + '"/>');
        names[i].forEach(function (w, k) {
          out.push('<text class="lab" x="' + x + '" y="' + (y - 12 + 10 * (k - (names[i].length - 1) / 2)) + '" text-anchor="middle" style="font-size:9.5px">' + w + "</text>");
        });
      }
      return out.join("");
    },
  };
})());
