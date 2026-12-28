/* P10, chapter 7: the two uranium clocks of one crystal, from which the reader lets lead out today. See figure.yaml. */
chbFigure("old-line-of-agreement", (function () {
  var W = 460, H = 330, L = 48, R = 440, FOOT = 274, TOP = 34, SLOW = 4468 / Math.LN2, FAST = 704 / Math.LN2, WIDE = 18, HIGH = 0.6;
  function ink(c) { return "color-mix(in srgb, " + c + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, colour) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (colour ? ' style="fill:' + ink(colour) + '"' : "") + ">" + s + "</text>";
  }
  function sx(q) { return L + (R - L) * q / WIDE; }
  function sy(q) { return FOOT - (FOOT - TOP) * q / HIGH; }
  function place(a, keep) { return [keep * (Math.exp(1000 * a / FAST) - 1), keep * (Math.exp(1000 * a / SLOW) - 1)]; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = place(v.age, 1 - v.lost / 100), fast = FAST * Math.log(1 + q[0]) / 1000, slow = SLOW * Math.log(1 + q[1]) / 1000;
      return { fast: fast, slow: slow, say: v.lost === 0 ? "agree" : fast - slow < 0.02 ? "hidden" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], i, q, d = "", a = place(v.age, 1), b = place(v.age, 1 - v.lost / 100);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      [0, 0.2, 0.4, 0.6].forEach(function (z) {
        out.push('<line class="grid" x1="' + L + '" y1="' + t.f2(sy(z)) + '" x2="' + R + '" y2="' + t.f2(sy(z)) + '"/>');
        out.push(text("num", L - 6, sy(z) + 4, vi ? String(z).replace(".", ",") : z, "end"));
      });
      [0, 3, 6, 9, 12, 15, 18].forEach(function (z) {
        out.push('<line class="grid" x1="' + t.f2(sx(z)) + '" y1="' + TOP + '" x2="' + t.f2(sx(z)) + '" y2="' + FOOT + '"/>');
        out.push(text("num", sx(z), FOOT + 16, z));
      });
      for (i = 0; i <= 118; i++) { q = place(0.025 * i, 1); d += (i ? "L" : "M") + t.f2(sx(q[0])) + " " + t.f2(sy(q[1])); }
      out.push('<path d="' + d + '" fill="none" stroke-width="2.6" style="stroke:' + ink("#C2410C") + '"/>');
      [1, 1.5, 2, 2.5].forEach(function (z) {
        q = place(z, 1);
        out.push('<circle r="3" cx="' + t.f2(sx(q[0])) + '" cy="' + t.f2(sy(q[1])) + '" style="fill:' + ink("#C2410C") + '"/>');
        out.push(text("num", sx(q[0]) - 9, sy(q[1]) - 9, z.toFixed(1).replace(".", vi ? "," : "."), "end", "#C2410C"));
      });
      out.push('<line x1="' + L + '" y1="' + FOOT + '" x2="' + t.f2(sx(a[0])) + '" y2="' + t.f2(sy(a[1])) + '" stroke-width="1.4" stroke-dasharray="4 3" style="stroke:var(--ink, #1a1a1a)"/>');
      out.push('<path class="axis" d="M' + L + " " + (TOP - 8) + "V" + FOOT + "H" + (R + 8) + '" fill="none"/>');
      out.push('<circle r="5" cx="' + t.f2(sx(a[0])) + '" cy="' + t.f2(sy(a[1])) + '" stroke-width="2" fill="none" style="stroke:var(--ink, #1a1a1a)"/>');
      out.push('<circle r="6" cx="' + t.f2(sx(b[0])) + '" cy="' + t.f2(sy(b[1])) + '" stroke-width="2" style="stroke:var(--ink, #1a1a1a);fill:#8A4B08;fill-opacity:.6"/>');
      out.push(text("lab", 6, 18, vi ? "chì-206 trên mỗi urani-238" : "lead-206 for each uranium-238", "start"));
      out.push(text("lab", R, FOOT - 12, vi ? "trên đường cong: tuổi, tỉ năm" : "on the curve: age, in thousand million years", "end", "#C2410C"));
      out.push(text("lab", (L + R) / 2, FOOT + 40, vi ? "chì-207 trên mỗi urani-235" : "lead-207 for each uranium-235"));
      return out.join("");
    }
  };
})());
