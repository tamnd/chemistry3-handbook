/* E1, chapter 13: twenty tests of a cream that does nothing, one after the other, and the share of all answers so far. See figure.yaml. */
chbFigure("twenty-people-again", (function () {
  var W = 400, H = 262, FLOOR = 172, UP = 2.4, LOW = 20, TEAL = "#0F6868", OCHRE = "#B45309", RED = "#BE123C", INK = "#5A6470";
  /* How many of 20 said yes. The same numbers are in figs/E1/_e1_13b.py, where a computer threw the coins. */
  var TESTS = [11, 15, 7, 9, 5, 9, 14, 11, 10, 10, 9, 10, 9, 13, 9, 11, 11, 9, 11, 12];
  var WORDS = { en: ["test", "13 of 20 or more", "this test"], vi: ["phép thử", "13 trên 20 trở lên", "phép thử này"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  function sum(n) { var s = 0, k; for (k = 0; k < n; k++) s += TESTS[k]; return s; }

  /* The interval of Wilson with 95 percent confidence, in percent. */
  function wilson(yes, n) {
    var z = 1.96, p = yes / n, d = 1 + z * z / n, mid = (p + z * z / (2 * n)) / d, half = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
    return [100 * (mid - half), 100 * (mid + half)];
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var yes = TESTS[v.test - 1], all = sum(v.test), l = wilson(all, 20 * v.test);
      return { people: yes, share: 5 * yes, all: 5 * all / v.test, low: l[0], high: l[1],
               say: v.test === 20 ? "end" : yes >= 13 ? "lucky" : yes <= 7 ? "unlucky" : v.test === 1 ? "first" : "plain" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x, hex, on, line = [], l;
      function up(p) { return FLOOR - UP * (p - LOW); }
      function at(n) { return 44 + 17 * n; }
      for (k = 20; k <= 80; k += 10) {
        y = up(k);
        out.push('<line x1="44" x2="392" y1="' + y + '" y2="' + y + '" stroke-width="' + (k > 20 ? 0.5 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="39" y="' + (y + 4) + '" text-anchor="end">' + k + " %</text>");
      }
      out.push('<line x1="44" x2="392" y1="' + up(65) + '" y2="' + up(65) + '" stroke-width="1.3" stroke-dasharray="5 4" style="' + ink("stroke", RED) + '"/>');
      out.push('<rect class="bg" x="276" y="' + (up(65) - 17) + '" width="118" height="14"/>');
      out.push('<text class="lab" x="392" y="' + (up(65) - 6) + '" text-anchor="end">' + words[1] + "</text>");
      l = [Math.max(m.low, 20), Math.min(m.high, 80)];
      out.push('<rect x="' + (at(v.test) - 7) + '" y="' + up(l[1]) + '" width="14" height="' + UP * (l[1] - l[0]) + '" stroke-width="1" style="' + ink("fill", OCHRE, 20) + ";" + ink("stroke", OCHRE) + '"/>');
      for (k = 1; k <= 20; k++) {
        on = k === v.test; hex = TESTS[k - 1] >= 13 ? RED : TEAL;
        if (k <= v.test) {
          line.push(at(k) + "," + up(5 * sum(k) / k));
          out.push('<circle cx="' + at(k) + '" cy="' + up(5 * TESTS[k - 1]) + '" r="' + (on ? 6 : 4) + '" stroke-width="' + (on ? 2 : 1) + '" style="' + ink("fill", hex, 70) + ";" + ink("stroke", hex) + '"/>');
        }
        if (k % 2 === 0) out.push('<text class="lab" x="' + at(k) + '" y="' + (FLOOR + 17) + '" text-anchor="middle">' + k + "</text>");
      }
      if (v.test > 1) out.push('<polyline points="' + line.join(" ") + '" fill="none" stroke-width="2.2" style="' + ink("stroke", OCHRE) + '"/>');
      out.push('<text class="lab" x="' + (words[0].length > 5 ? 2 : 39) + '" y="' + (FLOOR + 17) + '" text-anchor="' + (words[0].length > 5 ? "start" : "end") + '">' + words[0] + "</text>");
      out.push('<text class="lab" x="44" y="' + (FLOOR + 44) + '">' + words[2] + ": " + m.people + " / 20</text>");
      for (k = 0; k < 20; k++) {
        x = 53 + 17.4 * k; y = FLOOR + 66; on = k < m.people;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="7.6" stroke-width="1.2" style="' + (on ? ink("fill", TEAL, 45) : "fill:none") + ";" + ink("stroke", on ? TEAL : INK) + '"/>');
        out.push('<path d="' + (on ? "M" + (x - 3.6) + " " + (y + 1.5) + "Q" + x + " " + (y + 6.5) + " " + (x + 3.6) + " " + (y + 1.5)
                                   : "M" + (x - 3.4) + " " + (y + 3) + "H" + (x + 3.4)) + '" fill="none" stroke-width="1.2" style="' + ink("stroke", INK) + '"/>');
        out.push('<path d="M' + (x - 2.7) + " " + (y - 2.6) + "v1.6M" + (x + 2.7) + " " + (y - 2.6) + 'v1.6" fill="none" stroke-width="1.6" style="' + ink("stroke", INK) + '"/>');
      }
      return out.join("");
    },
  };
})());
