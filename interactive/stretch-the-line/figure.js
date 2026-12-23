/* S13, chapter 9: from a place to the straight line, from the line to a wavelength, and to a spot on the plate. The ten wavelengths
   (nm) are those of data/P1/moseley-1914, the line is 0.0498 (Z - 1.08) as in the law of the chapter. */
chbFigure("stretch-the-line", (function () {
  var W = 400, H = 268, X0 = 46, X1 = 388, Y0 = 150, Y1 = 14, LOW = 0.85, HIGH = 1.6, PY0 = 200, PY1 = 230, NEW = "#BE123C", OLD = "#0F6868";
  var TEN = { 20: 0.3368, 22: 0.2758, 23: 0.2519, 24: 0.2301, 25: 0.2111, 26: 0.1946, 27: 0.1798, 28: 0.1662, 29: 0.1549, 30: 0.1445 };

  function line(z) { return 0.0498 * (z - 1.08); }
  function X(z) { return X0 + (X1 - X0) * (z - 18.5) / 14; }
  function Y(q) { return Y0 - (Y0 - Y1) * (q - LOW) / (HIGH - LOW); }
  function P(nm) { return X0 + (X1 - X0) * (nm - 0.11) / 0.28; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function round(v, k) { return Math.round(v * k) / k; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function dashed(t, x, y, u, w) {
    return '<line x1="' + t.f2(x) + '" y1="' + t.f2(y) + '" x2="' + t.f2(u) + '" y2="' + t.f2(w) + '" stroke-width="1.8" stroke-dasharray="5 4" style="' + ink("stroke", NEW) + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var q = line(v.place), nm = 0.299792458 / (q * q);
      return { exact: nm, root: round(q, 1000), wave: round(nm, 1000), say: TEN[Math.round(v.place)] ? "measured" : "foretold" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", q = line(v.place), k;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X0 + '" y2="' + Y1 + '"/>');
      out.push('<line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>');
      for (k = 19; k <= 32; k += 1) { out.push(text("num", X(k), Y0 + 15, String(k))); }
      [0.9, 1.1, 1.3, 1.5].forEach(function (r) {
        out.push('<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(Y(r)) + '" x2="' + X0 + '" y2="' + t.f2(Y(r)) + '"/>');
        out.push(text("num", X0 - 9, Y(r) + 4, t.num(r, 1), "end"));
      });
      out.push('<line class="ref" x1="' + t.f2(X(18.5)) + '" y1="' + t.f2(Y(line(18.5))) + '" x2="' + t.f2(X(32.5)) + '" y2="' + t.f2(Y(line(32.5))) + '"/>');
      Object.keys(TEN).forEach(function (z) {
        out.push('<circle cx="' + t.f2(X(+z)) + '" cy="' + t.f2(Y(Math.sqrt(0.299792458 / TEN[z]))) + '" r="3" style="' + ink("fill", OLD) + '"/>');
        out.push('<line x1="' + t.f2(P(TEN[z])) + '" y1="' + PY0 + '" x2="' + t.f2(P(TEN[z])) + '" y2="' + PY1 + '" stroke-width="1.4" style="stroke:var(--ink-3, #8a8a8a)"/>');
      });
      out.push(dashed(t, X(v.place), Y0, X(v.place), Y(q)));
      out.push(dashed(t, X(v.place), Y(q), X0, Y(q)));
      out.push('<circle cx="' + t.f2(X(v.place)) + '" cy="' + t.f2(Y(q)) + '" r="5" style="' + ink("fill", NEW) + '"/>');
      out.push('<rect x="' + X0 + '" y="' + PY0 + '" width="' + (X1 - X0) + '" height="' + (PY1 - PY0) + '" fill="none" style="stroke:var(--ink-3, #8a8a8a)"/>');
      out.push('<line x1="' + t.f2(P(m.exact)) + '" y1="' + (PY0 - 6) + '" x2="' + t.f2(P(m.exact)) + '" y2="' + PY1 + '" stroke-width="3" style="' + ink("stroke", NEW) + '"/>');
      [0.15, 0.2, 0.25, 0.3, 0.35].forEach(function (nm) { out.push(text("num", P(nm), PY1 + 15, t.num(nm, 2))); });
      out.push(text("lab", X0 + 10, Y1 + 6, vi ? "căn của tần số" : "root of the frequency", "start"));
      out.push(text("lab", X1, Y0 + 31, vi ? "vị trí" : "place", "end"));
      out.push(text("lab", X1, PY1 + 31, vi ? "bước sóng, nm" : "wavelength, nm", "end"));
      return out.join("");
    },
  };
})());
