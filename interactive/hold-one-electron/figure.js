/* Q1, chapter 6: the second electron when the first one is held; see figure.yaml. */
chbFigure("hold-one-electron", (function () {
  var W = 460, H = 250, X0 = 40, L = 380, Y0 = 200, UP = 44, PURPLE = "#6D28D9", RED = "#BE123C";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function psi(j, x) { return Math.SQRT2 * Math.sin(j * Math.PI * x); }
  function f(sign, x, y) { return (psi(1, x) * psi(2, y) + sign * psi(2, x) * psi(1, y)) / Math.SQRT2; }
  function sums(sign, x) {                                         // the whole chance and the average distance, 2000 steps
    var a = 0, b = 0, i, y, w;
    for (i = 0; i < 2000; i++) { y = (i + 0.5) / 2000; w = Math.pow(f(sign, x, y), 2); a += w; b += w * Math.abs(y - x); }
    return [a / 2000, b / a];
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { minus: sums(-1, v.first)[1], plus: sums(1, v.first)[1], say: Math.abs(v.first - 0.5) < 0.01 ? "middle" : "side" }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', s, i, pts, n, x = X0 + L * v.first;
      for (s = 1; s > -2; s -= 2) {
        pts = ""; n = sums(s, v.first)[0];
        for (i = 0; i <= 200; i++) pts += (i ? "L" : "M") + t.f2(X0 + L * i / 200) + " " + t.f2(Y0 - UP * Math.pow(f(s, v.first, i / 200), 2) / n);
        out += '<path fill="none" stroke-width="' + (s > 0 ? 1.8 : 2.6) + '"' + (s > 0 ? ' stroke-dasharray="6 4"' : "") + " " + ink("stroke", PURPLE) + ' d="' + pts + '"/>';
      }
      out += line("axis", X0, Y0, X0 + L, Y0) + line("axis", X0, 24, X0, Y0, ' stroke-width="2.5"') + line("axis", X0 + L, 24, X0 + L, Y0, ' stroke-width="2.5"');
      out += line("", x, 34, x, Y0, ' stroke-width="1.4" stroke-dasharray="4 3" ' + ink("stroke", RED));
      out += '<circle r="6" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + Y0 + '"/>' + text("num", x, 28, vi ? "thứ nhất" : "first");
      out += text("num", X0, Y0 + 17, "0") + text("num", X0 + L, Y0 + 17, "L") + text("num", W / 2, Y0 + 17, vi ? "chỗ của electron thứ hai" : "place of the second electron");
      return out + text("num", W / 2, Y0 + 38, vi ? "nét liền: loại trừ; nét đứt: loại cộng" : "full line: minus kind; broken line: plus kind");
    },
  };
})());
