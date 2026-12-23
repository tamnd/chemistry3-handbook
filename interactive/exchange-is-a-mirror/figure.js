/* Q1, chapter 6: the exchange of two electrons as a mirror at the diagonal; see figure.yaml. */
chbFigure("exchange-is-a-mirror", (function () {
  var W = 460, H = 235, S = 150, N = 30, BLUE = "#1D4ED8", ORANGE = "#B45309", Y = 36;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function arrow(x1, y1, x2, y2, hex, w) {
    var a = Math.atan2(y2 - y1, x2 - x1), n = 4 + 2 * w, p = function (s) { return (x2 - n * Math.cos(a + s)).toFixed(2) + "," + (y2 - n * Math.sin(a + s)).toFixed(2); };
    return line("", x1, y1, x2 - 0.6 * n * Math.cos(a), y2 - 0.6 * n * Math.sin(a), ' stroke-width="' + w + '" ' + ink("stroke", hex)) +
      '<polygon ' + ink("fill", hex) + ' points="' + x2.toFixed(2) + "," + y2.toFixed(2) + " " + p(0.42) + " " + p(-0.42) + '"/>';
  }
  function psi(j, x) { return Math.SQRT2 * Math.sin(j * Math.PI * x); }
  function f(kind, x, y) { return (psi(1, x) * psi(2, y) + (kind < 1.5 ? 1 : -1) * psi(2, x) * psi(1, y)) / Math.SQRT2; }
  function plane(x0, kind, turned, vi) {                           // a raster of the function, electron 1 to the right and electron 2 upward
    var out = '<rect class="bg" x="' + x0 + '" y="' + Y + '" width="' + S + '" height="' + S + '"/>', d = S / N, i, k, a, b, z, best = [[0, 0, 0], [0, 0, 0]];
    for (i = 0; i < N; i++) for (k = 0; k < N; k++) {
      a = (i + 0.5) / N; b = (k + 0.5) / N; z = turned ? f(kind, b, a) : f(kind, a, b);
      if (z > best[0][0]) best[0] = [z, a, b];
      if (z < best[1][0]) best[1] = [z, a, b];
      if (Math.abs(z) > 0.12) out += '<rect stroke="none" fill-opacity="' + (0.72 * Math.abs(z) / 2.65).toFixed(2) + '" ' + ink("fill", z > 0 ? BLUE : ORANGE) + ' x="' + (x0 + i * d).toFixed(2) + '" y="' + (Y + S - (k + 1) * d).toFixed(2) + '" width="' + (d + 0.2).toFixed(2) + '" height="' + (d + 0.2).toFixed(2) + '"/>';
    }
    out += line("grid", x0, Y + S, x0 + S, Y) + '<rect fill="none" class="axis" x="' + x0 + '" y="' + Y + '" width="' + S + '" height="' + S + '"/>';
    for (i = 0; i < 2; i++) out += text("lab", x0 + S * best[i][1], Y + S * (1 - best[i][2]) + 5, i ? "\u2212" : "+");
    out += '<circle class="fill-ink" r="3" cx="' + (x0 + 0.2 * S) + '" cy="' + (Y + 0.3 * S) + '"/>' + text("num", x0 + 0.2 * S - 8, Y + 0.3 * S - 5, "P");
    return out + text("num", x0 + S / 2, Y + S + 16, "electron 1");
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      return { before: f(v.kind, 0.2, 0.7), after: f(v.kind, 0.7, 0.2), say: v.step < 1.5 ? "start" : v.step < 2.5 ? "mirror" : v.kind < 1.5 ? "plus" : "minus" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      out += plane(24, v.kind, false, vi) + text("num", 99, 26, vi ? "hàm sóng" : "the function");
      out += text("num", 15, Y + S / 2, "electron 2", "middle", ' transform="rotate(-90 15 ' + (Y + S / 2) + ')"');
      if (v.step > 1.5) out += arrow(184, Y + S / 2, 222, Y + S / 2, "#BE123C", 1.8) + plane(232, v.kind, true, vi) + text("num", 307, 26, vi ? "sau khi đổi chỗ" : "after the exchange");
      if (v.step > 2.5) out += text("num", 423, Y + S / 2 - 12, vi ? "thừa số" : "factor") + text("lab", 423, Y + S / 2 + 10, v.kind < 1.5 ? "+1" : "\u22121");
      return out;
    },
  };
})());
