/* S13, chapter 5: one drop between two steps of the hydrogen atom, its packet and its line; see figure.yaml. */
chbFigure("drops-on-the-ladder", (function () {
  var W = 400, H = 300, E = [-13.6, -3.40, -1.51, -0.85, -0.54, -0.38], X0 = 62, X1 = 380, LO = 390, HI = 720;

  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function y(n) { return 206 - 36 * (n - 1); }
  function px(w) { return X0 + (X1 - X0) * (w - LO) / (HI - LO); }
  // an approximate colour of the wavelength w in nm, as in figs/S13/_s13_lines.py
  function colour(w) {
    var c = w < 440 ? [(440 - w) / 60, 0, 1] : w < 490 ? [0, (w - 440) / 50, 1] : w < 510 ? [0, 1, (510 - w) / 20] :
      w < 580 ? [(w - 510) / 70, 1, 0] : w < 645 ? [1, (645 - w) / 65, 0] : [1, 0, 0];
    return "#" + c.map(function (x) { return ("0" + Math.round(255 * Math.pow(Math.max(0, x), 0.8)).toString(16)).slice(-2); }).join("");
  }
  function seen(w) { return w >= LO && w <= HI; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = E[v.from - 1] - E[v.to - 1];
      if (v.from === v.to) { return { energy: 0, wave: 0, say: "none" }; }
      var w = 1240 / Math.abs(d);
      return { energy: Math.abs(d), wave: w, say: d < 0 ? "up" : w < LO ? "ultraviolet" : w > HI ? "infrared" : "seen" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], n;
      for (n = 1; n <= 6; n++) {
        out.push('<line stroke="currentColor" stroke-width="1.6" x1="' + X0 + '" x2="300" y1="' + y(n) + '" y2="' + y(n) + '"/>');
        out.push(text("lab", X0 - 8, y(n) + 4, (vi ? "bậc " : "step ") + n, "end"));
        out.push(text("lab", 308, y(n) + 4, "\u2212" + t.num(-E[n - 1], n === 1 ? 1 : 2) + " eV", "start"));
      }
      var ok = m.wave && seen(m.wave), c = ok ? colour(m.wave) : "currentColor";
      if (v.from !== v.to) {
        var a = y(v.from), b = y(v.to), s = b > a ? 1 : -1;
        out.push('<line stroke="' + c + '" stroke-width="4" x1="180" x2="180" y1="' + a + '" y2="' + (b - 12 * s) + '"/>');
        out.push('<path fill="' + c + '" d="M173 ' + (b - 13 * s) + "L187 " + (b - 13 * s) + "L180 " + (b - s) + 'Z"/>');
      }
      out.push('<circle fill="none" stroke="#2563EB" stroke-width="1.4" cx="180" cy="' + y(v.from) + '" r="6"/>');
      out.push('<circle fill="#2563EB" cx="180" cy="' + y(v.to) + '" r="6"/>');
      out.push('<rect x="' + X0 + '" y="228" width="' + (X1 - X0) + '" height="30" fill="#161A22"/>');
      if (ok && v.from > v.to) {
        out.push('<line stroke="' + c + '" stroke-width="3" x1="' + t.f2(px(m.wave)) + '" x2="' + t.f2(px(m.wave)) + '" y1="228" y2="258"/>');
      }
      [400, 500, 600, 700].forEach(function (w) {
        out.push('<line stroke="currentColor" x1="' + t.f2(px(w)) + '" x2="' + t.f2(px(w)) + '" y1="258" y2="263"/>');
        out.push(text("lab", t.f2(px(w)), 277, String(w)));
      });
      out.push(text("lab", (X0 + X1) / 2, 294, vi ? "bước sóng, nm" : "wavelength, nm"));
      return out.join("");
    },
  };
})());
