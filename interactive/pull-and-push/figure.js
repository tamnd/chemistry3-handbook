/* B2, chapter 2: a neighbour takes B away, and the first step runs; see figure.yaml. */
chbFigure("pull-and-push", (function () {
  var W = 460, H = 250, RT = 8.314462618 * 310.15 / 1000, INKS = ["#A16207", "#0E7490", "#4D7C0F"], REST = "#0F6868", DARK = "#1F2937", GREY = "#6B7280", Y0 = 214, Y1 = 34;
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
  function arrow(x1, y, x2, w, hex) {
    var d = x2 > x1 ? 1 : -1, s = 4 + w;
    return line(x1, y, x2 - d * s, y, hex, w.toFixed(1)) + '<path d="M ' + f1(x2) + " " + f1(y) + " L " + f1(x2 - d * s * 1.5) + " " + f1(y - s * 0.8) + " L " + f1(x2 - d * s * 1.5) + " " + f1(y + s * 0.8) + ' Z" ' + ink("fill", hex) + "/>";
  }
  function Y(c) { return Y0 - (Math.log(c) / Math.LN10 + 2) / 6 * (Y0 - Y1); }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var K = Math.exp(-v.g / RT), x = K * Math.pow(10, v.p), j = x / (1 + x);
      return { b: 1000 * K / (1 + x), d: -RT * Math.log(1 + x), j: 100 * j, say: j < 0.05 ? "rest" : j > 0.8 ? "run" : "part" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, j = m.j / 100, rest = 1000 * Math.exp(-v.g / RT);
      var names = ["0.01", "0.1", "1", "10", "100", "1000", "10000"];
      out += axis(52, Y0, 200, Y0) + axis(52, Y0, 52, Y1);
      for (k = 0; k <= 6; k++) out += axis(48, Y(Math.pow(10, k - 2)), 52, Y(Math.pow(10, k - 2))) + text(45, Y(Math.pow(10, k - 2)) + 3.5, names[k], "end");
      out += box(70, Y(1000), 40, Y0 - Y(1000), INKS[0], 0.35) + box(136, Y(m.b), 40, Y0 - Y(m.b), INKS[1], 0.35);
      out += line(126, Y(rest), 186, Y(rest), REST, 2.2, "5 3") + text(156, Y(rest) - 6, vi ? "cân bằng" : "at rest");
      out += text(90, Y0 + 17, "A") + text(156, Y0 + 17, "B") + text(8, 16, vi ? "nồng độ, µmol/L" : "concentration, µmol/L", "start");
      for (k = 0; k < 3; k++) {
        out += '<circle cx="' + (242 + 95 * k) + '" cy="110" r="17" fill="' + INKS[k] + '" fill-opacity="0.2" stroke-width="1.5" ' + ink("stroke", INKS[k]) + "/>" + text(242 + 95 * k, 114, "ABC".charAt(k));
      }
      out += arrow(264, 101, 316, 5, DARK);
      if (j < 0.995) out += arrow(316, 121, 264, Math.max(5 * (1 - j), 0.4), GREY);
      if (j > 0.0005) out += arrow(359, 110, 411, Math.max(5 * j, 0.4), DARK);
      return decimals(out + text(337, 170, vi ? "độ dày mũi tên: lượng đi qua" : "width of an arrow: how much goes"), t);
    },
  };
})());
