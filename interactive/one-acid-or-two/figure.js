/* S15, chapter 11: the same number of OH- goes to three units of HCl and to three units of H2SO4.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-11-one-acid-or-two.py. */
chbFigure("one-acid-or-two", (function () {
  var W = 440, H = 262, MARK = "#0F6868", GREY = "#6B7280", UNITS = 3;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor, more) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (more || "") + ">" + s + "</text>"; }
  function ball(x, y, name, dark) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="13" stroke="currentColor" stroke-width="1.2" fill="' + (dark ? "#1F2937" : "#FFFFFF") + '"/>'
      + '<text x="' + x.toFixed(1) + '" y="' + (y + 4.5).toFixed(1) + '" text-anchor="middle" font-size="12" fill="' + (dark ? "#FFFFFF" : "#1F2937") + '">' + name + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { one: Math.max(UNITS - v.n, 0), two: Math.max(2 * UNITS - v.n, 0), say: v.n === 0 ? "none" : v.n < UNITS ? "both" : v.n === UNITS ? "first" : v.n < 2 * UNITS ? "second" : v.n === 2 * UNITS ? "done" : "over" };
    },
    draw: function (v, m, t) {
      var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], vi = t.lang === "vi";
      [["Cl\u207B", "HCl", 1, 16], ["SO\u2084\u00B2\u207B", "H\u2082SO\u2084", 2, 140]].forEach(function (a) {
        var n = a[2], y = a[3], i, j, x, u, seen = 0, all = UNITS * n;
        out.push(text(12, y + 30, "3 " + a[1], "start"));
        for (i = 0; i < UNITS; i++) {
          x = 124 + 84 * i;
          out.push('<rect x="' + (x - 26) + '" y="' + y + '" width="52" height="22" rx="5" fill="' + GREY + '" fill-opacity="0.14" stroke-width="1.2" ' + ink("stroke", GREY) + "/>" + text(x, y + 16, a[0]));
          for (j = 0; j < n; j++) {
            u = x + (j - (n - 1) / 2) * 36;
            out.push(ball(u, y + 42, "H\u207A", false));
            if (seen < v.n) out.push('<line x1="' + u + '" y1="' + (y + 55) + '" x2="' + u + '" y2="' + (y + 66) + '" stroke-width="2" ' + ink("stroke", MARK) + "/>" + ball(u, y + 79, "OH\u207B", true));
            else out.push('<circle cx="' + u + '" cy="' + (y + 79) + '" r="13" fill="none" stroke="currentColor" stroke-opacity="0.45" stroke-width="1" stroke-dasharray="3 3"/>');
            seen++;
          }
        }
        /* OH- with no partner */
        var over = Math.max(v.n - all, 0);
        for (i = 0; i < over; i++) out.push(ball(362 + 30 * (i % 3), y + 79 - 30 * Math.floor(i / 3), "OH\u207B", true));
        out.push(text(392, y + (over > 3 ? 32 : 16), over ? (vi ? "dư " : "left over: ") + over : (vi ? "còn " + (all - v.n) + " H\u207A" : "H\u207A left: " + (all - v.n))));
      });
      out.push('<line x1="12" y1="126" x2="428" y2="126" class="grid"/>');
      return out.join("");
    },
  };
})());
