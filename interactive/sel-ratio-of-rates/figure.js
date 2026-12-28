/* T6, chapter 3: A becomes B and B becomes C in a tube. The reader sets the ratio of the two constants and the place where the tube ends. See figure.yaml. */
chbFigure("sel-ratio-of-rates", (function () {
  var W = 460, H = 270, X0 = 50, X1 = 415, Y0 = 220, Y1 = 40, END = 8, VIOLET = "#6D28D9", OCHRE = "#B7791F", COAL = "#57534E";
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function hill(u, q) { return Math.abs(q - 1) < 1e-9 ? u * Math.exp(-u) : (Math.exp(-q * u) - Math.exp(-u)) / (1 - q); }
  function top(q) { return Math.abs(q - 1) < 1e-9 ? 1 : Math.log(q) / (q - 1); }
  function sx(u) { return X0 + (X1 - X0) * u / END; }
  function sy(p) { return Y0 - (Y0 - Y1) * p; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = v.ratio / 100, b = hill(v.stop, q), u = top(q), best = hill(u, q);
      return { b: b, best: best, time: u, used: 100 * (1 - Math.exp(-v.stop)), say: b > 0.99 * best ? "top" : v.stop < u ? "early" : "late" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", q = v.ratio / 100, k, c = Math.exp(-v.stop);
      var out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      function line(f, hex, dash) {
        var d = "", i, u;
        for (i = 0; i <= 160; i++) { u = END * i / 160; d += (i ? "L" : "M") + t.f2(sx(u)) + " " + t.f2(sy(f(u))); }
        return '<path d="' + d + '" fill="none" stroke-width="2.4"' + (dash ? ' stroke-dasharray="6 4"' : "") + ' style="stroke:' + ink(hex) + '"/>';
      }
      for (k = 0; k <= 5; k++) {
        out += '<line class="grid" x1="' + X0 + '" y1="' + t.f2(sy(k / 5)) + '" x2="' + X1 + '" y2="' + t.f2(sy(k / 5)) + '"/>';
        out += '<text class="num" x="' + (X0 - 7) + '" y="' + t.f2(sy(k / 5) + 4) + '" text-anchor="end">' + t.num(k / 5, 1) + "</text>";
      }
      for (k = 0; k <= END; k += 2) out += '<text class="num" x="' + t.f2(sx(k)) + '" y="' + (Y0 + 17) + '" text-anchor="middle">' + k + "</text>";
      out += '<path class="axis" d="M' + X0 + " " + Y1 + "V" + Y0 + "H" + X1 + '" fill="none"/>';
      out += line(function (u) { return Math.exp(-u); }, VIOLET) + line(function (u) { return 1 - Math.exp(-u) - hill(u, q); }, COAL, true) + line(function (u) { return hill(u, q); }, OCHRE);
      out += '<line class="grid" x1="' + t.f2(sx(v.stop)) + '" y1="' + Y1 + '" x2="' + t.f2(sx(v.stop)) + '" y2="' + Y0 + '" style="stroke:' + ink("#111827") + '"/>';
      out += '<circle cx="' + t.f2(sx(m.time)) + '" cy="' + t.f2(sy(m.best)) + '" r="6" fill="none" stroke-width="1.6" style="stroke:' + ink(OCHRE) + '"/>';
      out += '<circle cx="' + t.f2(sx(v.stop)) + '" cy="' + t.f2(sy(m.b)) + '" r="4" style="fill:' + ink(OCHRE) + '"/>';
      out += '<rect x="432" y="' + Y1 + '" width="16" height="' + t.f2(sy(c + m.b) - Y1) + '" style="fill:' + COAL + ';fill-opacity:.6"/>';
      out += '<rect x="432" y="' + t.f2(sy(c + m.b)) + '" width="16" height="' + t.f2(sy(c) - sy(c + m.b)) + '" style="fill:' + OCHRE + ';fill-opacity:.7"/>';
      out += '<rect x="432" y="' + t.f2(sy(c)) + '" width="16" height="' + t.f2(Y0 - sy(c)) + '" style="fill:' + VIOLET + ';fill-opacity:.6"/>';
      out += '<text class="lab" x="' + X0 + '" y="20" text-anchor="start">' + (vi ? "phần: A tím, B nâu, C nét đứt" : "share: A violet, B brown, C dashed") + "</text>";
      out += '<text class="lab" x="' + X1 + '" y="' + (Y0 + 37) + '" text-anchor="end">' + (vi ? "k\u2081t, số cơ hội của bước thứ nhất" : "k\u2081t, the chances of the first step") + "</text>";
      return out;
    }
  };
})());
