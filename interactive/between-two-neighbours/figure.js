/* E1, chapter 13: what each name of a list can be at least and at most, from the order and two known steps. See figure.yaml. */
chbFigure("between-two-neighbours", (function () {
  var W = 400, H = 230, FLOOR = 180, TOP = 22, N = 12, KNOWN = 4, LINE = 9, TEAL = "#0F6868", OCHRE = "#B45309", RED = "#BE123C", INK = "#5A6470";
  var WORDS = { en: ["urea", "preservative"], vi: ["urea", "chất bảo quản"] };

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }

  /* The least and the most, in percent. Those before the urea are not less than it, those after it are not more. */
  function limits(k, u) {
    if (k === KNOWN) return [u, u];
    if (k >= LINE) return [0, 1];
    if (k > KNOWN) return [0, u];
    var after = u * (LINE - KNOWN - 1) + (N - LINE + 1);
    return [k === 1 ? Math.max(u, (100 - u - after) / 3) : u, (100 - u * (KNOWN - k)) / k];
  }

  /* One decimal, and none for a whole number, in the form of the language. */
  function number(x, t) { var r = Math.round(x * 10) / 10; return t.num(r, r % 1 ? 1 : 0); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = limits(v.place, v.urea);
      return { least: l[0], most: l[1], grams: l[1] / 2,
               say: v.place === 1 ? "first" : v.place < KNOWN ? "before" : v.place === KNOWN ? "known" : v.place < LINE ? "after" : "line" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, y, x, l, hex, on;
      function up(p) { return FLOOR - (FLOOR - TOP) * p / 100; }
      for (k = 0; k <= 100; k += 20) {
        y = up(k);
        out.push('<line x1="44" x2="392" y1="' + y + '" y2="' + y + '" stroke-width="' + (k ? 0.5 : 1.6) + '" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="39" y="' + (y + 4) + '" text-anchor="end">' + k + " %</text>");
      }
      for (k = 1; k <= N; k++) {
        l = limits(k, v.urea); x = 44 + 29 * (k - 0.5); on = k === v.place;
        hex = k === KNOWN ? OCHRE : k >= LINE ? RED : TEAL;
        y = Math.max(2.5, up(l[0]) - up(l[1]));
        out.push('<rect x="' + (x - 9.5) + '" y="' + (up(l[0]) - y) + '" width="19" height="' + y + '" stroke-width="' + (on ? 2.4 : 0.9) + '" style="' + ink("fill", hex, on ? 60 : 22) + ";" + ink("stroke", hex) + '"/>');
        if (on) out.push('<circle cx="' + x + '" cy="' + (FLOOR + 14) + '" r="10" stroke-width="1.6" style="' + ink("fill", hex, 18) + ";" + ink("stroke", hex) + '"/>');
        out.push('<text class="lab" x="' + x + '" y="' + (FLOOR + 18) + '" text-anchor="middle">' + k + "</text>");
      }
      l = limits(v.place, v.urea); x = 44 + 29 * (v.place - 0.5);
      out.push('<text class="lab" x="' + x + '" y="' + (up(l[1]) - 7) + '" text-anchor="middle">' + number(l[1], t) + "</text>");
      if (l[0] > 12) out.push('<text class="lab" x="' + x + '" y="' + (up(l[0]) + 14) + '" text-anchor="middle">' + number(l[0], t) + "</text>");
      out.push('<text class="lab" x="' + (44 + 29 * 3.5) + '" y="' + (FLOOR + 40) + '" text-anchor="middle">' + words[0] + "</text>");
      out.push('<text class="lab" x="' + (44 + 29 * 8.5) + '" y="' + (FLOOR + 40) + '" text-anchor="middle">' + words[1] + "</text>");
      return out.join("");
    },
  };
})());
