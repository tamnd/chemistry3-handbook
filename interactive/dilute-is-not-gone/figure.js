/* F2, chapter 13: 40 dots stand for the 0.10 mol of acid in one litre. The reader adds water, and the tank fills; the dots spread and
   their number stays. On the right two bars: the concentration falls and the amount does not. See figure.yaml. */
chbFigure("dilute-is-not-gone", (function () {
  var W = 400, H = 250, BLUE = "#1F6FB5", WATER = "#3B78A8", GOOD = "#0F6868", N = 40;
  var WORDS = { en: ["concentration", "amount of acid", "of 10 L"], vi: ["nồng độ", "lượng acid", "trên 10 L"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  /* Even steps to the right and golden steps upwards: the dots fill the box evenly at each height. */
  function spot(i) { return [(i + 0.5) / N, (0.5 + 0.618034 * i) % 1]; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var volume = 1 + v.water, conc = 0.1 / volume;
      return { conc: conc, ph: -Math.log(conc) / Math.LN10, amount: conc * volume, say: v.water === 0 ? "start" : v.water === 9 ? "end" : "more" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, volume = 1 + v.water, high = 20 * volume, floor = 228, x0 = 24, x1 = 204, i, p, y;
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'];
      out.push('<rect x="' + x0 + '" y="' + (floor - high) + '" width="' + (x1 - x0) + '" height="' + high + '" style="' + ink("fill", BLUE, Math.round(8 + 52 / volume)) + '"/>');
      out.push('<line x1="' + x0 + '" x2="' + x1 + '" y1="' + (floor - high) + '" y2="' + (floor - high) + '" stroke-width="1.2" style="' + ink("stroke", WATER) + '"/>');
      for (i = 0; i < N; i++) {
        p = spot(i);
        out.push('<circle cx="' + (x0 + 6 + p[0] * (x1 - x0 - 12)).toFixed(1) + '" cy="' + (floor - 4 - p[1] * (high - 8)).toFixed(1) + '" r="3" style="' + ink("fill", BLUE) + '"/>');
      }
      out.push('<polyline class="axis" fill="none" points="' + x0 + ",20 " + x0 + "," + floor + " " + x1 + "," + floor + " " + x1 + ',20"/>');
      out.push('<text class="lab" x="' + (x1 + 6) + '" y="' + (floor - high + 4) + '" text-anchor="start">' + volume + " L</text>");
      [[words[0], 1 / volume, WATER], [words[1], 1, GOOD]].forEach(function (b, k) {
        y = 84 + 74 * k;
        out.push('<text class="lab" x="262" y="' + (y - 8) + '" text-anchor="start">' + b[0] + "</text>");
        out.push('<rect class="grid" x="262" y="' + y + '" width="120" height="16" fill="none"/>');
        out.push('<rect x="262" y="' + y + '" width="' + (120 * b[1]).toFixed(1) + '" height="16" style="' + ink("fill", b[2]) + '"/>');
      });
      return out.join("");
    },
  };
})());
