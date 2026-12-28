/* B2, chapter 2: the level of a tub with a tap and a drain; see figure.yaml. */
chbFigure("level-of-the-tub", (function () {
  var W = 460, H = 262, BLUE = "#2563EB", DARK = "#1F2937", GREY = "#6B7280", TOP = 60, FOOT = 212, X0 = 262, X1 = 446;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function f1(x) { return x.toFixed(1); }
  function text(x, y, s, anchor) { return '<text class="num" x="' + f1(x) + '" y="' + f1(y) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function axis(x1, y1, x2, y2) { return '<line class="axis" x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '"/>'; }
  function line(x1, y1, x2, y2, hex, w, dash) {
    return '<line x1="' + f1(x1) + '" y1="' + f1(y1) + '" x2="' + f1(x2) + '" y2="' + f1(y2) + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="' + dash + '"' : "") + " " + ink("stroke", hex) + "/>";
  }
  function box(x, y, w, h, hex, o) {
    return '<rect x="' + f1(x) + '" y="' + f1(y) + '" width="' + f1(w) + '" height="' + f1(Math.max(h, 0)) + '" fill="' + hex + '" fill-opacity="' + o + '" stroke-width="1.3" ' + ink("stroke", hex) + "/>";
  }
  function level(v, m) { return Math.min(40, v.k === 0 ? 12 + v.a * m / 5 : v.a / v.k + (12 - v.a / v.k) * Math.exp(-v.k * m / 5)); }
  function Y(c) { return FOOT - c / 40 * (FOOT - TOP); }
  function X(m) { return X0 + m / 60 * (X1 - X0); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var l = level(v, v.m), o = v.k * l;
      return { l: l, o: o, say: l >= 40 ? "over" : v.a === 0 && v.k === 0 ? "closed" : Math.abs(v.a - o) < 0.05 ? "steady" : v.a > o ? "up" : "down" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, d = "", h, end;
      out += '<rect x="24" y="' + f1(Y(m.l)) + '" width="170" height="' + f1(FOOT - Y(m.l)) + '" fill="' + BLUE + '" fill-opacity="0.3"/>';
      if (v.a > 0) out += line(60, 40, 60, Y(m.l), BLUE, (0.7 * v.a).toFixed(1));
      if (m.o > 0.02) out += line(166, FOOT, 166, 236, BLUE, Math.min(0.7 * m.o, 14).toFixed(1));
      out += line(24, TOP - 4, 24, FOOT, DARK, 2.5) + line(194, TOP - 4, 194, FOOT, DARK, 2.5) + line(23, FOOT, 157, FOOT, DARK, 2.5) + line(175, FOOT, 195, FOOT, DARK, 2.5);
      if (v.k === 0) out += line(155, FOOT, 177, FOOT, GREY, 5);
      out += box(36, 24, 48, 10, GREY, 0.5) + box(53, 34, 14, 6, GREY, 0.5);
      out += text(92, 33, (vi ? "vào: " : "in: ") + v.a.toFixed(0) + " L/min", "start") + text(148, 238, (vi ? "ra: " : "out: ") + m.o.toFixed(1) + " L/min", "end");
      out += axis(X0, FOOT, X1, FOOT) + axis(X0, FOOT, X0, TOP);
      for (k = 0; k <= 40; k += 10) out += axis(X0 - 4, Y(k), X0, Y(k)) + text(X0 - 7, Y(k) + 3.5, k, "end");
      for (k = 0; k <= 60; k += 20) out += axis(X(k), FOOT, X(k), FOOT + 4) + text(X(k), FOOT + 17, k);
      for (k = 0; k <= 120; k++) d += (k ? " L " : "M ") + f1(X(k / 2)) + " " + f1(Y(level(v, k / 2)));
      if (v.k > 0 && v.a <= 40.001 * v.k) {
        end = v.a / v.k;
        out += line(X0, Y(end), X1, Y(end), GREY, 1, "5 4");
        h = 5 / v.k * Math.LN2;
        if (Math.abs(end - 12) > 0.5) out += line(X(h), FOOT, X(h), Y(level(v, h)), GREY, 1.2, "2 3") + text(X(h) + 4, FOOT - 7, vi ? "nửa đường" : "half of the way", "start");
      }
      out += '<path d="' + d + '" fill="none" stroke-width="2.4" ' + ink("stroke", BLUE) + "/>" + '<circle cx="' + f1(X(v.m)) + '" cy="' + f1(Y(m.l)) + '" r="5" ' + ink("fill", BLUE) + "/>";
      return decimals(out + text(X0 - 20, 46, vi ? "mực nước, cm" : "level, cm", "start") + text((X0 + X1) / 2, 252, vi ? "thời gian, min" : "time, min"), t);
    },
  };
})());
