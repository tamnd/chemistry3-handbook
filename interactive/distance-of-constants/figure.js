/* A1, chapter 5: an acid with two protons, whose second constant moves away from the first; see figure.yaml. */
chbFigure("distance-of-constants", (function () {
  var W = 400, H = 250, KW = 1e-14, X0 = 32, X1 = 268, Y0 = 208, Y1 = 26, END = 75, BLUE = "#1D4ED8", ORANGE = "#B45309", VIOLET = "#6D28D9";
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
      var d = v.second - 3, pks = [3, v.second], first = ph(25.025, pks, 0.1) - ph(24.975, pks, 0.1), last = ph(50.05, pks, 0.1) - ph(49.95, pks, 0.1);
      return { distance: d, share: 100 / (1 + 2 * Math.pow(10, -d / 2)), first: first, last: last,
        say: d < 2.65 ? "one" : first < 0.4 ? "small" : "two" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = frame(vi, 25), pks = [3, v.second];
      out.push(line("ref", X(25), Y0, X(25), Y1), line("ref", X(50), Y0, X(50), Y1), curve(pks, 0.1));
      out.push(text("lab", 284, 60, vi ? "khoảng cách" : "distance", "start", BLUE), text("lab", 284, 78, t.num(m.distance, 1), "start", BLUE));
      out.push(text("lab", 284, 108, vi ? "dạng giữa" : "middle form", "start", ORANGE), text("lab", 284, 126, t.num(m.share, 1) + " %", "start", ORANGE));
      return out.join("");
    },
  };
})());
