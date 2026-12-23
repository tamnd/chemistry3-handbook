/* E1, chapter 14: drops of iodine into a cup of juice until the blue stays. See figure.yaml. */
chbFigure("drops-until-blue", (function () {
  var W = 360, H = 236, BLUE = "#1E3A8A", JUICE = "#F2C230", IODINE = "#8A4B12", INK = "#5A6470";
  /* The drop after which the blue stays, for each cup. One of them belongs to the blank. */
  var END = [34, 27, 20];
  var WORDS = { en: ["each bundle: five drops", "cup"], vi: ["mỗi cụm là năm giọt", "cốc"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function blob(x, y, r, part) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" style="' + ink("fill", BLUE, part) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var net = Math.max(0, v.drops - 1), left = END[v.cup - 1] - v.drops;
      return { net: net, amount: net * 40 / 29, say: v.drops === 0 ? "empty" : left > 4 ? "gone" : left > 0 ? "slow" : left === 0 ? "stay" : "over" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y, on = m.say === "stay" || m.say === "over";
      /* The syringe with iodine, upright over the cup, and the drop that falls. */
      out.push('<rect x="92" y="4" width="16" height="42" stroke-width="1.4" style="' + ink("fill", IODINE, 70) + ";" + ink("stroke", INK) + '"/>');
      out.push('<path d="M98 46v9h4v-9" fill="none" stroke-width="1.4" style="' + ink("stroke", INK) + '"/>');
      if (v.drops > 0) out.push('<path d="M100 62q6 9 0 13q-6 -4 0 -13" style="' + ink("fill", IODINE, 85) + '"/>');
      /* The cup on white paper, and its liquid. */
      out.push('<rect class="bg" x="10" y="206" width="180" height="7" stroke-width="1" style="' + ink("stroke", INK) + '"/>');
      out.push('<path d="M41 116L52 204H148L159 116Z" style="' + (on ? ink("fill", BLUE, m.say === "stay" ? 38 : 70) : ink("fill", JUICE, 32)) + '"/>');
      if (m.say === "gone") out.push(blob(100, 126, 8, 45));
      if (m.say === "slow") out.push(blob(100, 136, 17, 40) + blob(84, 148, 11, 34) + blob(117, 150, 12, 34) + blob(101, 162, 10, 30));
      out.push('<path d="M34 84L52 204H148L166 84" fill="none" stroke-width="2" style="' + ink("stroke", INK) + '"/>');
      out.push('<text class="lab" x="100" y="229" text-anchor="middle">' + words[1] + " " + v.cup + "</text>");
      /* The tally of the drops: four strokes and one across. */
      out.push('<text class="lab" x="210" y="20">' + words[0] + "</text>");
      for (k = 0; k < v.drops; k++) {
        x = 212 + 48 * (Math.floor(k / 5) % 3); y = 36 + 58 * Math.floor(k / 15);
        out.push('<path d="' + (k % 5 < 4 ? "M" + (x + 8 * (k % 5) + 3) + " " + y + "v30" : "M" + (x - 3) + " " + (y + 24) + "l36 -18") +
                 '" fill="none" stroke-width="2.2" stroke-linecap="round" style="' + ink("stroke", on && k >= END[v.cup - 1] - 1 ? BLUE : IODINE) + '"/>');
      }
      return out.join("");
    },
  };
})());
