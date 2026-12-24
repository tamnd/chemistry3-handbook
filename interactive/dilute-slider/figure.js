/* A2, chapter 5: an alcohol is thinned, and the free O-H takes the place of the bound one; see figure.yaml. */
chbFigure("dilute-slider", (function () {
  var W = 460, H = 235, PURPLE = "#86198F";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function X(n) { return 20 + (3800 - n) / 800 * 420; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var n = Math.pow(10, v.thin), x = 100 / n, f = (Math.sqrt(1 + 4 * x) - 1) / (2 * x);
      return { times: n, free: 100 * f, say: f < 0.25 ? "crowd" : f < 0.6 ? "both" : "free" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", f = m.free / 100, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', d = "", n, a;
      for (n = 3000; n <= 3800; n += 4) {
        a = f * Math.exp(-Math.pow((n - 3640) / 18, 2)) + (1 - f) * Math.exp(-Math.pow((n - 3340) / 156, 2));
        d += (n > 3000 ? "L" : "M") + t.f2(X(n)) + " " + t.f2(180 - 140 * Math.pow(10, -a));
      }
      out += '<path fill="none" stroke-width="1.8" ' + ink("stroke", PURPLE) + ' d="' + d + '"/>' + line("axis", 20, 180, 440, 180);
      for (n = 3800; n >= 3000; n -= 200) out += line("axis", X(n), 180, X(n), 185) + text("num", X(n), 199, n);
      out += text("num", X(3640), 26, vi ? "tự do" : "free") + text("num", X(3340), 26, vi ? "có láng giềng" : "bound");
      return out + text("num", 230, 222, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹");
    },
  };
})());
