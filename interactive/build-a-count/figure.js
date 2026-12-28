/* I3, chapter 2: the covalent count, line by line, and the electrons on nine clouds with two seats each. See figure.yaml. */
chbFigure("build-a-count", (function () {
  var W = 480, H = 330, METAL = "#64748B", GIFT = "#1D4ED8", EXTRA = "#7C3AED";
  var NAMES = { 4: "Ti Zr Hf", 5: "V Nb Ta", 6: "Cr Mo W", 7: "Mn Tc Re", 8: "Fe Ru Os", 9: "Co Rh Ir", 10: "Ni Pd Pt" };
  function word(x, y, s, side, style) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (side || "start") + '" style="' + (style || "") + '">' + s + "</text>"; }
  function dot(x, y, kind) {                                    // m: of the metal, open. g: of a neighbour, filled. c: from a negative charge. A dash: an empty seat.
    var s = kind === "m" ? "fill:var(--paper, #ffffff);stroke:" + METAL + ";stroke-width:2.2" : kind === "g" ? "fill:" + GIFT + ";stroke:" + GIFT + ";stroke-width:2.2"
      : kind === "c" ? "fill:" + EXTRA + ";stroke:" + EXTRA + ";stroke-width:2.2" : "fill:none;stroke:" + METAL + ";stroke-width:1;stroke-dasharray:2 2";
    return '<circle cx="' + x + '" cy="' + y + '" r="5" style="' + s + '"/>';
  }
  function count(v) { return v.group + 5 * v.ring + 2 * v.pairs + v.singles - v.charge; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = count(v), d = 18 - n;
      return { total: n, missing: d, say: d === 0 ? "full" : d === 2 ? "place" : d === 1 ? "odd" : d > 2 ? "short" : "above" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, x, y;
      var rows = [[(vi ? "kim loại: " : "metal: ") + NAMES[v.group], v.group], [(vi ? "vòng: " : "rings: ") + v.ring + " \u00d7 5", 5 * v.ring], ["L: " + v.pairs + " \u00d7 2", 2 * v.pairs],
        ["X: " + v.singles + " \u00d7 1", v.singles], [(vi ? "điện tích: " : "charge: ") + (v.charge > 0 ? "+" : v.charge < 0 ? "\u2212" : "") + Math.abs(v.charge), v.charge > 0 ? "\u2212" + v.charge : v.charge < 0 ? "+" + (-v.charge) : "0"]];
      rows.forEach(function (r, i) { out.push(word(14, 34 + 30 * i, r[0]), word(196, 34 + 30 * i, String(r[1]), "end")); });
      out.push('<line class="axis" x1="12" y1="' + 166 + '" x2="200" y2="166"/>');
      out.push(word(14, 190, vi ? "tổng" : "total", "start", "font-weight:700"), word(196, 190, String(m.total), "end", "font-weight:700"));
      var line = [], own = v.group - Math.max(v.charge, 0), gifts = 5 * v.ring + 2 * v.pairs + v.singles;
      for (k = 0; k < own; k += 1) line.push("m");
      for (k = 0; k < gifts; k += 1) line.push("g");
      for (k = 0; k < -v.charge; k += 1) line.push("c");
      for (k = 0; k < 9; k += 1) {                              // nine clouds: five above, four below
        x = k < 5 ? 246 + 50 * k : 271 + 50 * (k - 5);
        y = k < 5 ? 58 : 122;
        out.push('<circle cx="' + x + '" cy="' + y + '" r="21" style="fill:none;stroke:' + METAL + ';stroke-width:1.6"/>', dot(x - 8, y, line[2 * k]), dot(x + 8, y, line[2 * k + 1]));
      }
      out.push(word(346, 22, vi ? "chín đám mây, 18 chỗ" : "nine clouds, 18 seats", "middle"));
      out.push('<rect x="222" y="172" width="248" height="50" rx="6" style="fill:none;stroke:' + METAL + ';stroke-width:1.6"/>');
      for (k = 18; k < line.length; k += 1) out.push(dot(238 + 24 * ((k - 18) % 10), k < 28 ? 187 : 208, line[k]));
      out.push(word(346, 242, vi ? "băng ghế" : "the bench", "middle"));
      out.push(dot(22, 270, "m"), word(34, 275, vi ? "của kim loại" : "of the metal"), dot(172, 270, "g"), word(184, 275, vi ? "của hàng xóm" : "of a neighbour"));
      out.push(dot(330, 270, "c"), word(342, 275, vi ? "từ điện tích âm" : "from the charge"));
      if (v.charge > 0) out.push(word(14, 308, vi ? "Điện tích dương: kim loại mất " + v.charge + "." : "Positive charge: the metal has " + v.charge + " less."));
      return out.join("");
    },
  };
})());
