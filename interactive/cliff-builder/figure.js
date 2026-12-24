/* A1, chapter 5: the height of the cliff for a strength and a concentration of your choice; see figure.yaml. */
chbFigure("cliff-builder", (function () {
  var W = 400, H = 250, KW = 1e-14, X0 = 32, X1 = 268, Y0 = 208, Y1 = 26, END = 40, BLUE = "#1D4ED8", ORANGE = "#B45309", VIOLET = "#6D28D9";
  // The volume of strong base for a pH, from the charges: v = 25 (z c - d)/(cb + d) with d = h - KW/h.
  function base(p, pks, c) {
    var h = Math.pow(10, -p), d = h - KW / h, top = 0, sum = 1, term = 1, i;
    for (i = 0; i < pks.length; i++) { term *= Math.pow(10, p - pks[i]); sum += term; top += (i + 1) * term; }
    return 25 * (c * top / sum - d) / (c + d);
  }
  function ph(v, pks, c) {
    var lo = 0, hi = 14 + Math.log(c) / Math.LN10 - 1e-10, i, x;
    for (i = 0; i < 60; i++) { x = (lo + hi) / 2; if (base(x, pks, c) < v) lo = x; else hi = x; }
    return (lo + hi) / 2;
  }
  function X(v) { return X0 + (X1 - X0) * v / END; }
  function Y(p) { return Y0 - (Y0 - Y1) * p / 14; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(c, x, y, u, w, more) {
    return '<line class="' + c + '" x1="' + x.toFixed(2) + '" y1="' + y.toFixed(2) + '" x2="' + u.toFixed(2) + '" y2="' + w.toFixed(2) + '"' + (more || "") + "/>";
  }
  function text(c, x, y, s, side, hex) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "middle") + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ">" + s + "</text>";
  }
  function frame(vi, step) {
    var out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], p, x;
    for (p = 0; p <= 14; p += 2) { if (p) out.push(line("grid", X0, Y(p), X1, Y(p))); out.push(text("num", X0 - 5, Y(p) + 3.5, p, "end")); }
    for (x = 0; x <= END; x += step) out.push(text("num", X(x), Y0 + 14, x));
    out.push(line("axis", X0, Y0, X1 + 4, Y0), line("axis", X0, Y0, X0, Y1 - 6), text("lab", X0 + 6, Y1 - 9, "pH", "start"));
    out.push(text("lab", X1, Y0 + 30, vi ? "base thêm vào, mL" : "base added, mL", "end"));
    return out;
  }
  // The curve is computed from the pH to the volume, so the steep parts have as many points as the flat ones.
  function curve(pks, c) {
    var pts = [], p, v, a = ph(0, pks, c), z = ph(END, pks, c), i;
    for (i = 0; i <= 500; i++) { p = a + (z - a) * i / 500; v = base(p, pks, c); pts.push(X(Math.max(0, Math.min(END, v))).toFixed(2) + "," + Y(p).toFixed(2)); }
    return '<polyline class="path" style="' + ink("stroke", BLUE) + '" points="' + pts.join(" ") + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = Math.pow(10, v.power), low = ph(24.975, [v.pka], c), high = ph(25.025, [v.pka], c), g = high - low;
      return { height: g, conc: c, middle: ph(25, [v.pka], c), low: low, high: high, say: g >= 2 ? "eye" : g >= 0.4 ? "meter" : "none" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = frame(vi, 10), a = Y(m.low), b = Y(m.high);
      out.push(line("ref", X(25), Y0, X(25), Y1), curve([v.pka], m.conc));
      out.push('<rect x="' + t.f2(X(25) - 5) + '" y="' + t.f2(b) + '" width="10" height="' + t.f2(Math.max(a - b, 1)) + '" fill-opacity="0.45" style="' + ink("fill", ORANGE) + '"/>');
      out.push(text("lab", 284, 60, vi ? "chiều cao" : "height", "start", ORANGE), text("lab", 284, 78, t.num(m.height, 2), "start", ORANGE));
      out.push(text("lab", 284, 104, vi ? "trong ± 0,1 %" : "within ± 0.1 %", "start"), text("lab", 284, 122, vi ? "thể tích" : "of the volume", "start"));
      return out.join("");
    },
  };
})());
