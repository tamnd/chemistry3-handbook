/* P6, chapter 10: the hole and the hill of the smooth pair curve of argon at a temperature, and B as their difference; see
   figure.yaml. The curve is f(r) r r, and the areas are times 2 pi N_A. */
chbFigure("warm-the-pair", (function () {
  var W = 460, H = 270, S0 = 0.3486, DEEP = 118, NA = 6.02214076e23, PER = 2 * Math.PI * NA * 1e-21, LINE = "#0F6868", GREY = "#6B7280";
  var X0 = 46, X1 = 290, FOOT = 222, TOP = 34, LOW = -0.12, HIGH = 0.38, BARS = 370, kept = {};
  function f(r, T) {
    if (r < 0.2) return -1;
    var s = Math.pow(S0 / r, 6);
    return Math.exp(-4 * DEEP * (s * s - s) / T) - 1;
  }
  function areas(T) {                                           // the rule of the middle up to 2.5 nm, and the tail beyond it
    if (kept[T]) return kept[T];
    var hole = 0, hill = 4 * DEEP * Math.pow(S0, 6) / (3 * Math.pow(2.5, 3) * T), i, r, y;
    for (i = 0; i < 2500; i++) { r = (i + 0.5) * 0.001; y = f(r, T) * r * r * 0.001; if (y < 0) hole -= y; else hill += y; }
    return (kept[T] = [PER * hole, PER * hill]);
  }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = areas(v.T), b = a[0] - a[1];
      return { hole: a[0], hill: a[1], b: b, say: Math.abs(b) < 0.25 ? "equal" : b < 0 ? "hill" : "hole" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, r, line = "", hole = "", hill = "", U = (FOOT - TOP) / 240;
      function X(r) { return X0 + (X1 - X0) * r; }
      function Y(y) { return FOOT - (FOOT - TOP) * (y - LOW) / (HIGH - LOW); }
      [-0.1, 0, 0.1, 0.2, 0.3].forEach(function (y) { out += '<line class="grid" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(y)) + '" y2="' + t.f2(Y(y)) + '"/>' + text("num", X0 - 6, Y(y) + 4, String(y).replace("-", "\u2212"), "end"); });
      [0, 0.2, 0.4, 0.6, 0.8, 1].forEach(function (x) { out += '<line class="axis" x1="' + t.f2(X(x)) + '" x2="' + t.f2(X(x)) + '" y1="' + FOOT + '" y2="' + (FOOT + 4) + '"/>' + text("num", X(x), FOOT + 17, x); });
      for (i = 0; i <= 250; i++) {
        r = i * 0.004;
        var at = " " + t.f2(X(r)) + " " + t.f2(Y(f(r, v.T) * r * r));
        line += (i ? "L" : "M") + at;
        if (r <= S0) hole += "L" + at; else hill += "L" + at;
      }
      out += '<path d="M' + t.f2(X(0)) + " " + t.f2(Y(0)) + hole + "L" + t.f2(X(S0)) + " " + t.f2(Y(0)) + 'Z" style="fill:' + GREY + ';fill-opacity:0.35"/>';
      out += '<path d="M' + t.f2(X(S0)) + " " + t.f2(Y(0)) + hill + "L" + t.f2(X(1)) + " " + t.f2(Y(0)) + 'Z" style="fill:' + LINE + ';fill-opacity:0.3"/>';
      out += '<line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + t.f2(Y(0)) + '" y2="' + t.f2(Y(0)) + '"/><line class="axis" x1="' + X0 + '" x2="' + X0 + '" y1="' + FOOT + '" y2="' + TOP + '"/><line class="axis" x1="' + X0 + '" x2="' + X1 + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      out += '<path d="' + line + '" style="fill:none;stroke:' + ink(LINE) + ';stroke-width:2.4"/>';
      [[m.hole, GREY, vi ? "hố" : "hole", 0], [m.hill, LINE, vi ? "đồi" : "hill", 1]].forEach(function (b) {
        var x = BARS - 40 + 52 * b[3], h = U * b[0];
        out += '<rect x="' + x + '" y="' + t.f2(FOOT - h) + '" width="34" height="' + t.f2(h) + '" style="fill:' + b[1] + ";fill-opacity:0.4;stroke:" + ink(b[1]) + '"/>' + text("num", x + 17, FOOT - h - 6, b[0].toFixed(1)) + text("lab", x + 17, FOOT + 17, b[2]);
      });
      out += '<line class="axis" x1="' + (BARS - 48) + '" x2="' + (BARS + 56) + '" y1="' + FOOT + '" y2="' + FOOT + '"/>';
      out += text("lab", 8, 18, "f(r) r\u00B2, nm\u00B2", "start") + text("lab", (X0 + X1) / 2, FOOT + 40, vi ? "khoảng cách r, nm" : "distance r, nm") + text("lab", BARS + 4, FOOT + 40, vi ? "diện tích, cm\u00B3/mol" : "areas, cm\u00B3/mol");
      return decimals(out, t);
    }
  };
})());
