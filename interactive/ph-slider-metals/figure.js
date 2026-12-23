/* A1, chapter 7: the conditional constant of four metals against the pH; see figure.yaml. */
chbFigure("ph-slider-metals", (function () {
  var W = 420, H = 260, X0 = 34, X1 = 340, Y0 = 212, Y1 = 26, TOP = 26, PKA = [0, 1.5, 2, 2.66, 6.16, 10.24], LINE = 8;
  // key, log K, colour, words, side of the letters
  var ROWS = [["fe", 25.1, "#9A3412", "Fe³⁺"], ["zn", 16.5, "#475569", "Zn²⁺"], ["ca", 10.69, "#1D4ED8", "Ca²⁺"], ["mg", 8.79, "#0F766E", "Mg²⁺"]];
  // The logarithm of the share of the free EDTA that has no proton.
  function loga(ph) {
    var sum = 1, term = 1, i;
    for (i = PKA.length - 1; i >= 0; i--) { term *= Math.pow(10, PKA[i] - ph); sum += term; }
    return -Math.log(sum) / Math.LN10;
  }
  function X(p) { return X0 + (X1 - X0) * p / 14; }
  function Y(k) { return Y0 - (Y0 - Y1) * k / TOP; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(c, x, y, u, w) { return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"/>'; }
  function text(c, x, y, s, side, hex, more) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (more || "") + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = loga(v.ph), m = { alpha: a, count: 0 };
      ROWS.forEach(function (r) { m[r[0]] = r[1] + a; if (m[r[0]] >= LINE) m.count++; });
      m.say = m.count === 4 && v.ph > 11 ? "solid" : ["none", "one", "two", "three", "four"][m.count];
      return m;
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, k;
      for (k = 0; k <= 24; k += 4) { if (k) out.push(line("grid", X0, Y(k), X1, Y(k))); out.push(text("num", X0 - 5, Y(k) + 3.5, k, "end")); }
      for (p = 0; p <= 14; p += 2) out.push(text("num", X(p), Y0 + 14, p));
      out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6), text("lab", X0 + 6, Y1 - 9, "log K′", "start"), text("lab", X1, Y0 + 30, "pH", "end"));
      out.push(line("ref", X0, Y(LINE), X1, Y(LINE)), line("ref", X(v.ph), Y0, X(v.ph), Y1));
      ROWS.forEach(function (r) {
        var on = m[r[0]] >= LINE, pts = [], y;
        for (p = 0; p <= 140; p++) { y = r[1] + loga(p / 10); if (y >= 0) pts.push(X(p / 10).toFixed(2) + "," + Y(y).toFixed(2)); }
        out.push('<polyline class="path" opacity="' + (on ? 1 : 0.35) + '" style="' + ink("stroke", r[2]) + '" points="' + pts.join(" ") + '"/>');
        if (m[r[0]] >= 0) out.push('<circle cx="' + t.f2(X(v.ph)) + '" cy="' + t.f2(Y(m[r[0]])) + '" r="' + (on ? 5 : 3) + '" style="' + ink("fill", r[2]) + '"/>');
        out.push(text("lab", X1 + 10, Y(r[1]) + 4, r[3] + (on ? " ✓" : ""), "start", r[2], on ? ' font-weight="bold"' : ""));
      });
      out.push(text("num", X1 - 4, Y(LINE) + 13, vi ? "vạch 8" : "line of 8", "end"));
      return out.join("");
    },
  };
})());
