/* Q2, chapter 13: two energy curves of one crystal, the gap between them, and the root of its mean square. See figure.yaml.
   The still twin is figs/Q2/q2-13-two-curves-one-number.py. */
chbFigure("two-curves-one-number", (function () {
  var W = 440, H = 400, X0 = 62, X1 = 400, T = [32, 190], B = [240, 376];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(x1, y1, x2, y2, paint, more) {
    return "<line " + paint + ' x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (more || "") + "/>";
  }
  function X(v) { return X0 + (X1 - X0) * (v - 15) / 2; }
  function E(v) { return T[1] - (T[1] - T[0]) * v / 20; }
  function G(v) { return (B[0] + B[1]) / 2 - (B[1] - B[0]) * v / 40; }
  function clip(v, a) { return Math.max(-a, Math.min(a, v)); }
  function way(f, paint, top) {
    var d = "", k, v, y;
    for (k = 0; k <= 100; k++) {
      v = 15 + k / 50; y = f(v);
      if (y <= top) d += (d ? "L" : "M") + X(v).toFixed(1) + " " + (top === 20 ? E(y) : G(clip(y, 20))).toFixed(1);
    }
    return '<path fill="none" ' + paint + ' stroke-width="2.5" d="' + d + '"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = 10 - v.k, s = v.shift, b = 2 * v.k * s, c = -v.k * s * s;
      var d = Math.sqrt(Math.max(0, a * a / 5 + b * b / 3 + c * c + 2 * a * c / 3));
      return { delta: d, say: d < 1e-9 ? "same" : Math.abs(s) < 1e-9 ? "place" : d < 1 ? "close" : "apart" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k;
      function one(x) { return 10 * (x - 16) * (x - 16); }
      function two(x) { return v.k * (x - 16 - v.shift) * (x - 16 - v.shift); }
      for (k = 0; k <= 20; k += 5) {
        out.push(line(X0, E(k), X1, E(k), 'stroke="currentColor"', ' stroke-opacity="' + (k ? 0.15 : 0.9) + '"'), text(X0 - 6, E(k) + 4, t.num(k, 0), "end"));
      }
      for (k = -20; k <= 20; k += 10) out.push(line(X0, G(k), X1, G(k), 'stroke="currentColor"', ' stroke-opacity="' + (k ? 0.15 : 0.9) + '"'), text(X0 - 6, G(k) + 4, t.num(k, 0), "end"));
      var d = "M" + X(15) + " " + G(0);
      for (k = 0; k <= 100; k++) d += "L" + X(15 + k / 50).toFixed(1) + " " + G(clip(one(15 + k / 50) - two(15 + k / 50), 20)).toFixed(1);
      out.push("<path " + ink("fill", "#BE123C") + ' fill-opacity="0.2" d="' + d + "L" + X(17) + " " + G(0) + 'Z"/>');
      out.push(way(one, ink("stroke", "#1D4ED8"), 20), way(two, ink("stroke", "#166534") + ' stroke-dasharray="8 4"', 20));
      out.push(way(function (x) { return one(x) - two(x); }, ink("stroke", "#BE123C"), 1e9));
      for (k = 0; k < 5; k++) out.push(text(X(15 + k / 2), 392, t.num(15 + k / 2, 1)));
      out.push("<g " + ink("fill", "#1D4ED8") + ">" + text(X(16) - 60, 52, vi ? "chương trình 1" : "program 1", "middle") + "</g>");
      out.push("<g " + ink("fill", "#166534") + ">" + text(X(16) + 60, 52, vi ? "chương trình 2" : "program 2", "middle") + "</g>");
      out.push(text(4, 13, vi ? "năng lượng, meV" : "energy, meV", "start"), text(4, 222, vi ? "khoảng cách, meV" : "gap, meV", "start"));
      return out.join("");
    },
  };
})());
