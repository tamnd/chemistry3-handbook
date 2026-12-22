/* F2, chapter 1: slices with holes. On each day every slice is open in the way of the arrow or shut, by chance. The reader chooses how many
   slices there are and how often one is open, and goes through the 365 days of a year. See figure.yaml. */
chbFigure("slices-with-holes", (function () {
  var W = 400, H = 236, OIL = "#C08A1E", HOT = "#B3471B", Y = 96, DAYS = 365;

  /* A fixed row of chance numbers from 0 to 100: the same day and the same slice always give the same number. */
  function chance(day, slice) {
    var x = Math.imul(day, 73856093) ^ Math.imul(slice, 19349663);
    x = Math.imul(x ^ (x >>> 15), 2246822507);
    x = Math.imul(x ^ (x >>> 13), 3266489909);
    return 100 * ((x ^ (x >>> 16)) >>> 0) / 4294967296;
  }
  function stop(day, n, open) {                       // the number of the slice that stops the arrow, 0 when none does
    for (var i = 1; i <= n; i++) if (chance(day, i) >= open) return i;
    return 0;
  }
  function mix(kind, colour, part, other) { return kind + ":color-mix(in srgb, " + colour + " " + part + "%, " + other + ")"; }
  var INK = "var(--ink, #1a1a1a)", PAPER = "var(--paper, #ffffff)";

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var through = 0, d, s = stop(v.day, v.slices, v.open);
      for (d = 1; d <= DAYS; d++) if (!stop(d, v.slices, v.open)) through++;
      return { stopped: s, through: through, expect: DAYS * Math.pow(v.open / 100, v.slices), say: s ? "held" : "through" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n = v.slices, step = 330 / n, i, x, hole, end, d, u, w, y0 = 186;
      end = m.stopped ? 35 + step * (m.stopped - 0.5) - 17 : 388;
      var line = mix("stroke", HOT, 78, INK), front = [];
      for (i = 1; i <= n; i++) {
        x = 35 + step * (i - 0.5);
        hole = chance(v.day, i) < v.open;
        out.push('<polygon points="' + [[x - 14, 34], [x + 14, 16], [x + 14, 156], [x - 14, 174]].map(function (p) { return p.join(","); }).join(" ") + '" stroke-width="1.2" style="' + mix("fill", OIL, 38, PAPER) + ";" + mix("stroke", OIL, 78, INK) + '"/>');
        u = hole ? Y : (chance(v.day, i + 50) < 50 ? 56 : 134);
        out.push('<ellipse cx="' + x + '" cy="' + u + '" rx="8" ry="13" stroke-width="1" style="fill:' + PAPER + ";" + mix("stroke", OIL, 78, INK) + '"/>');
        if (!m.stopped || i < m.stopped) front.push('<line x1="' + (x - 3) + '" y1="' + Y + '" x2="' + (i === n ? end : Math.min(end, x + step - 14)) + '" y2="' + Y + '" stroke-width="3" style="' + line + '"/>');
      }
      out.push('<line x1="6" y1="' + Y + '" x2="' + Math.min(end, 35 + step / 2 - 14) + '" y2="' + Y + '" stroke-width="3" style="' + line + '"/>', front.join(""));
      out.push('<polygon points="' + end + "," + (Y - 7) + " " + (end + 9) + "," + Y + " " + end + "," + (Y + 7) + '" stroke="none" style="' + mix("fill", HOT, 78, INK) + '"/>');
      w = 388 / DAYS;                                 // the year: one line for each day, dark where the arrow got through
      out.push('<rect x="6" y="' + y0 + '" width="388" height="22" stroke="none" style="' + mix("fill", INK, 9, PAPER) + '"/>');
      for (d = 1; d <= DAYS; d++) if (!stop(d, n, v.open)) out.push('<rect x="' + (6 + w * (d - 1)).toFixed(2) + '" y="' + y0 + '" width="' + (w + 0.3).toFixed(2) + '" height="22" stroke="none" style="' + mix("fill", HOT, 78, INK) + '"/>');
      x = 6 + w * (v.day - 0.5);
      out.push('<polygon points="' + (x - 6) + "," + (y0 + 33) + " " + (x + 6) + "," + (y0 + 33) + " " + x + "," + (y0 + 24) + '" class="axis" style="fill:' + INK + '"/>');
      return out.join("");
    },
  };
})());
