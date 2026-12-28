/* P5, chapter 7: a lamp and the light that lost one step, on two scales. See figure.yaml. */
chbFigure("shift-stays-when-the-lamp-changes", (function () {
  var W = 460, H = 260, SHAKE = "#C2410C";
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function ink(hex) { return "color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function up(k) { return 24 + 412 * (25500 - k) / 15500; }
  function low(nm) { return 24 + 412 * (nm - 380) / 580; }
  function lines(a, b, y, f2, below) {
    var s = '<path d="M' + f2(a) + " " + y + "v-44" + '" style="stroke:var(--ink, #1a1a1a);stroke-width:3.4"/>';
    if (b - a > 0.5) {
      s += '<path d="M' + f2(b) + " " + y + "v-44" + '" style="stroke:' + ink(SHAKE) + ';stroke-width:2.4;stroke-dasharray:4 3"/>';
      s += '<path d="M' + f2(a) + " " + (y - 50) + "H" + f2(b) + '" style="stroke:' + ink(SHAKE) + ';stroke-width:1.4"/>';
      if (b - a > 10) s += '<path d="M' + f2(b) + " " + (y - 50) + "l-7 -3.5v7z" + '" style="fill:' + ink(SHAKE) + '"/>';
    }
    return s + text("num", Math.max(40, Math.min(415, (a + b) / 2)), y - 57, below);
  }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var k = 1e7 / v.nm, line = k - v.step, out = 1e7 / line;
      return { lamp: k, line: line, out: out, far: out - v.nm, say: v.step < 1 ? "same" : out > 750 ? "dark" : "seen" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k;
      out += lines(up(m.lamp), up(m.line), 92, t.f2, v.step + " cm⁻¹") + lines(low(v.nm), low(m.out), 212, t.f2, t.f2(m.far).slice(0, -1) + " nm");
      out += '<path class="axis" d="M24 92H436M24 212H436" style="fill:none"/>';
      for (k = 25000; k >= 10000; k -= 5000) out += '<path class="axis" d="M' + t.f2(up(k)) + ' 92v5"/>' + text("num", up(k), 109, k);
      for (k = 400; k <= 900; k += 100) out += '<path class="axis" d="M' + t.f2(low(k)) + ' 212v5"/>' + text("num", low(k), 229, k);
      out += text("lab", 24, 16, vi ? "đen: đèn, cam: vạch mới" : "black: the lamp, orange: the new line", "start");
      return decimals(out + text("lab", 436, 127, vi ? "số sóng, cm⁻¹" : "wavenumber, cm⁻¹", "end") + text("lab", 436, 248, vi ? "bước sóng, nm" : "wavelength, nm", "end"), t);
    }
  };
})());
