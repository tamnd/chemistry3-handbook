/* I2, chapter 8: nine clouds of the metal and six sums of the ligands give fifteen levels, in three steps. See figure.yaml. */
chbFigure("diagram-in-three-steps", (function () {
  var W = 480, H = 330, M = 92, X = 238, L = 402;                                   // the middles of the three columns
  var AIMS = "#7C3AED", BETWEEN = "#0F766E", LIGAND = "#1D4ED8", GREY = "#64748B";
  // name, index, star, how many, height, colour, the step in which it comes, the height of its partner in the metal
  var FLOORS = [
    ["a", "1g", "", 1, 268, LIGAND, 1, 108], ["t", "1u", "", 3, 246, LIGAND, 1, 78], ["e", "g", "", 2, 224, LIGAND, 2, 172], ["t", "2g", "", 3, 172, BETWEEN, 3, 172],
    ["e", "g", "*", 2, 122, AIMS, 2, 172], ["a", "1g", "*", 1, 66, GREY, 1, 108], ["t", "1u", "*", 3, 40, GREY, 1, 78]];
  function lit(c) { return "fill:color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + side + '" style="' + (style || "") + '">' + s + "</text>"; }
  function line(a, b, c, d, style) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + c.toFixed(1) + '" y2="' + d.toFixed(1) + '" style="' + style + '"/>'; }
  function arrow(x, y, up) {
    var a = up ? y - 9 : y + 9, s = up ? 4 : -4;
    return '<path d="M' + x + " " + (up ? y + 7 : y - 7) + "V" + a + "M" + (x - 3) + " " + (a + s) + "L" + x + " " + a + "L" + (x + 3) + " " + (a + s) + '" style="fill:none;stroke:var(--ink, #1a1a1a);stroke-width:1.4"/>';
  }
  function flight(x, y, n, hue, held) {                                             // held: how many electrons stand on each line
    var wide = 22 * n + 5 * (n - 1), out = "", k, a;
    for (k = 0; k < n; k += 1) {
      a = x - wide / 2 + 27 * k;
      out += line(a, y, a + 22, y, "stroke:" + hue + ";stroke-width:3.2");
      if (held && held[k] > 0) out += arrow(a + (held[k] > 1 ? 7 : 11), y, true);
      if (held && held[k] > 1) out += arrow(a + 15, y, false);
    }
    return out;
  }
  function half(n) { return (22 * n + 5 * (n - 1)) / 2; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { levels: [0, 8, 12, 15][v.step], electrons: [0, 8, 12, 12 + v.d][v.step], say: ["apart", "round", "aims", "whole"][v.step] };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], left = 6 - [0, 4, 6, 6][v.step], k, held = [];
      FLOORS.forEach(function (f) {
        if (v.step < f[6]) return;
        var from = f[7] === 172 ? half(5) : f[7] === 108 ? half(1) : half(3), now = f[6] === v.step ? ";stroke-width:1.8" : ";stroke-width:1";
        out.push(line(M + from + 3, f[7], X - half(f[3]) - 4, f[4], "stroke:" + (now === ";stroke-width:1" ? "#8A94A3" : f[5]) + ";stroke-dasharray:4 3" + now));
        if (f[6] < 3) out.push(line(L - half(6) / 2 - 24, 205, X + 72, f[4], "stroke:" + (now === ";stroke-width:1" ? "#8A94A3" : f[5]) + ";stroke-dasharray:4 3" + now));
      });
      out.push(flight(M, 172, 5, GREY, v.step < 3 ? [v.d > 0 ? 1 : 0, v.d > 1 ? 1 : 0, v.d > 2 ? 1 : 0, 0, 0] : null), flight(M, 108, 1, GREY), flight(M, 78, 3, GREY));
      out.push(word(M - half(5) - 5, 177, "d", "end"), word(M - half(3) - 5, 113, "s", "end"), word(M - half(3) - 5, 83, "p", "end"));
      for (k = 0; k < 6; k += 1) held.push(k < left ? 2 : 0);
      for (k = 0; k < 6; k += 1) {
        var a = L - 57 + 20 * k;
        out.push(line(a, 205, a + 16, 205, "stroke:" + LIGAND + ";stroke-width:3.2"));
        if (held[k]) out.push(arrow(a + 5, 205, true), arrow(a + 11, 205, false));
      }
      FLOORS.forEach(function (f, i) {
        if (v.step < f[6]) return;
        out.push(flight(X, f[4], f[3], f[5], i < 3 ? [2, 2, 2] : i === 3 ? [v.d > 0 ? 1 : 0, v.d > 1 ? 1 : 0, v.d > 2 ? 1 : 0] : null));
        out.push(word(X + half(f[3]) + 4, f[4] + 5, f[0] + '<tspan dy="4" font-size="80%">' + f[1] + "</tspan>" + (f[2] ? '<tspan dy="-8">*</tspan>' : ""), "start", lit(f[5])));
      });
      out.push(word(M, 306, vi ? "kim loại" : "metal", "middle"), word(X, 306, vi ? "phức chất" : "complex", "middle"), word(L, 306, vi ? "sáu phối tử" : "six ligands", "middle"));
      out.push(word(M, 324, "5 + 1 + 3 = 9", "middle"), word(X, 324, String(m.levels), "middle"), word(L, 324, "6", "middle"));
      return out.join("");
    },
  };
})());
