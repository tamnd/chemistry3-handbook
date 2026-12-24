/* F1, chapter 13: the pH of ethanoic acid with 0.10 mol/L by halving. The upper graph shows the plus charge less the minus
   charge over the whole range from pH 1 to pH 7, with the interval that is left. The lower one shows only this interval, at
   the same width each time, so that the curve turns into a straight line; see figure.yaml. The colours are those of the
   chapter (figs/F1/_f1_13.py), mixed with the ink of the page. */
chbFigure("halve-the-ph", (function () {
  var W = 400, H = 300, PLUS = "#B3471B", MINUS = "#2F6690", ROOT = "#0F6868";
  var KA = Math.pow(10, -4.76), KW = 1e-14, C = 0.10;
  var X0 = 58, X1 = 384;

  function minus(h) { return KA * C / (h + KA) + KW / h; }
  function over(p) { var h = Math.pow(10, -p); return h - minus(h); }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '" ' + (extra || "") + ">" + s + "</text>";
  }
  function walk(n) {
    var lo = 1, hi = 7, m = 4, i, low = false;
    for (i = 1; i <= n; i++) {
      m = (lo + hi) / 2;
      low = over(m) > 0;
      if (i < n) { if (low) lo = m; else hi = m; }
    }
    return { lo: lo, hi: hi, m: m, low: low };
  }
  function seg(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '" ' + (extra || "") + "/>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var w = walk(Math.round(v.n)), h = Math.pow(10, -w.m);
      return { n: Math.round(v.n), guess: w.m, plus: 1000 * h, minus: 1000 * minus(h), width: w.hi - w.lo, lo: w.lo, hi: w.hi, say: w.low ? "low" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], pts, i, p, q, top, y, col = m.say === "low" ? PLUS : MINUS;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');

      function curve(lo, hi, size, ymid, half) {
        var r = "", open = false, k, yy;
        for (k = 0; k <= 300; k++) {
          p = lo + (hi - lo) * k / 300; q = over(p) / size;
          if (Math.abs(q) > 1) { open = false; continue; }
          yy = ymid - half * q;
          r += (open ? " L" : " M") + t.f2(X0 + (X1 - X0) * k / 300) + " " + t.f2(yy);
          open = true;
        }
        return '<path fill="none" class="line" stroke-width="1.7" d="' + r + '"/>';
      }

      // above: the whole range, with the interval that is left
      function X(a) { return X0 + (X1 - X0) * (a - 1) / 6; }
      out.push('<rect x="' + t.f2(X(m.lo)) + '" y="22" width="' + t.f2(Math.max(1, X(m.hi) - X(m.lo))) + '" height="88" fill="currentColor" opacity="0.14"/>');
      for (i = 1; i <= 7; i++) { out.push(seg("grid", X(i), 22, X(i), 110)); out.push(text("num", X(i), 122, t.num(i, 0))); }
      out.push(seg("axis", X0, 66, X1, 66));
      out.push(text("num", X0 - 6, 69.5, "0", "end"));
      out.push(text("lab", X0 - 6, 32, vi ? "dương" : "plus", "end")); out.push(text("lab", X0 - 6, 108, vi ? "âm" : "minus", "end"));
      out.push(curve(1, 7, 0.02, 66, 44));
      out.push(seg("m", X(m.guess), 60, X(m.guess), 72, 'stroke-width="3" ' + ink("stroke", col)));

      // below: only the interval that is left, always at the same width
      function Z(a) { return X0 + (X1 - X0) * (a - m.lo) / (m.hi - m.lo); }
      out.push(seg("ref", X(m.lo), 126, X0, 158) + seg("ref", X(m.hi), 126, X1, 158));
      top = Math.min(0.02, Math.max(Math.abs(over(m.lo)), Math.abs(over(m.hi))));
      out.push('<rect x="' + X0 + '" y="160" width="' + (X1 - X0) + '" height="100" fill="currentColor" opacity="0.07"/>');
      out.push(seg("axis", X0, 210, X1, 210));
      out.push(text("num", X0 - 6, 213.5, "0", "end"));
      out.push(curve(m.lo, m.hi, top, 210, 48));
      y = Math.max(-1, Math.min(1, over(m.guess) / top));
      out.push(seg("m", Z(m.guess), 160, Z(m.guess), 260, 'stroke-width="1.2" ' + ink("stroke", col)));
      out.push('<circle r="4" cx="' + t.f2(Z(m.guess)) + '" cy="' + t.f2(210 - 48 * y) + '" ' + ink("fill", col) + "/>");
      out.push(text("num", X0, 274, t.num(m.lo, 4), "start"));
      out.push(text("num", X1, 274, t.num(m.hi, 4), "end"));
      out.push(text("num", Z(m.guess), 274, t.num(m.guess, 4)));
      out.push(text("lab", X1, 292, "pH", "end"));
      return out.join("");
    }
  };
})());
