/* P10, chapter 9: a flock of sixty atoms on the way from the water into a leaf, six of them marked; see figure.yaml. */
chbFigure("one-with-a-bell", (function () {
  var W = 480, H = 300, ATOMS = 60, MARKED = 6, STAY = 0.82, STEPS = 12, BELL = "#1D4ED8", GREY = "#6B7280", WATER = "#0E7490", LEAF = "#15803D";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, hex) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (hex ? ink("fill", hex) : "") + '">' + s + "</text>"; }
  function flock(run) {
    var s = run * 7919 + 17, out = [], i, k, when;
    for (i = 0; i < ATOMS; i++) {
      when = STEPS + 1;
      for (k = 1; k <= STEPS; k++) {
        s = s * 48271 % 2147483647;
        if (s / 2147483647 > STAY && k < when) when = k;
      }
      out.push(when);
    }
    return out;
  }
  function arrived(when, step, n) { return when.slice(0, n).filter(function (w) { return w <= step; }).length; }
  function room(x, hex) { return '<rect x="' + x + '" y="34" width="214" height="172" rx="8" style="fill-opacity:0.10;stroke-width:1.5;' + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>'; }
  function bar(y, share, hex) {
    return '<rect x="120" y="' + y + '" width="270" height="14" style="fill:none;stroke-width:1;' + ink("stroke", GREY) + '"/><rect x="120" y="' + y + '" width="' + (270 * share).toFixed(1) + '" height="14" style="' + ink("fill", hex) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var when = flock(v.run), all = arrived(when, v.step, ATOMS), some = arrived(when, v.step, MARKED), a = 100 * all / ATOMS, b = 100 * some / MARKED;
      return { all: a, marked: b, gap: b - a, say: v.step === 0 ? "start" : Math.abs(b - a) <= 10 ? "near" : "far" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", when = flock(v.run), i, spot, x, y, big, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += room(16, WATER) + room(250, LEAF) + word(123, 24, vi ? "nước" : "water", "middle") + word(357, 24, vi ? "lá" : "leaf", "middle");
      for (i = 0; i < ATOMS; i++) {
        spot = (i * 37 + 11) % ATOMS;
        x = 32 + 20 * (spot % 10) + (when[i] <= v.step ? 234 : 0);
        y = 52 + 27 * Math.floor(spot / 10);
        big = i < MARKED;
        if (big) out += '<circle cx="' + x + '" cy="' + y + '" r="8.5" style="fill:none;stroke-width:1.6;' + ink("stroke", BELL) + '"/>';
        out += '<circle cx="' + x + '" cy="' + y + '" r="4.6" style="' + (big ? "" : "fill-opacity:0.55;") + ink("fill", big ? BELL : GREY) + '"/>';
      }
      out += word(112, 238, vi ? "mọi nguyên tử" : "all atoms", "end") + bar(227, m.all / 100, GREY) + word(398, 238, t.num(m.all, 0) + " %", "start");
      return out + word(112, 268, vi ? "có đánh dấu" : "marked ones", "end", BELL) + bar(257, m.marked / 100, BELL) + word(398, 268, t.num(m.marked, 0) + " %", "start", BELL);
    },
  };
})());
