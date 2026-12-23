/* E1, chapter 3: the balance of hydroxyapatite at 37 degrees C. A point for the calcium and the pH of the water at a tooth, and the line where
   as much mineral comes as goes. Phosphate is four times the calcium. See figure.yaml. */
chbFigure("slide-the-mineral", (function () {
  var W = 440, H = 250, X0 = 40, X1 = 330, Y0 = 200, Y1 = 30, RED = "#BE123C", TEAL = "#0F6868", INK = "#5A6470", STRENGTH = 0.05;
  var WORDS = { en: ["calcium in the water, mmol/L", "pH", "tooth", "out", "in"], vi: ["calcium trong nước, mmol/L", "pH", "răng", "ra", "vào"] };
  var ROOT = Math.sqrt(STRENGTH), LINE = [], k;

  function ink(kind, hex, part) { return kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + "%, var(--" + (part ? "paper, #ffffff" : "ink, #1a1a1a") + "))"; }
  function act(z) { return Math.pow(10, -0.5237 * z * z * (ROOT / (1 + ROOT) - 0.3 * STRENGTH)); }
  /* the pH of the balance, by halving */
  function balance(ca) {
    var k1 = Math.pow(10, -2.196), k2 = Math.pow(10, -7.185), k3 = Math.pow(10, -12.19), kw = Math.pow(10, -13.62), lo = 3, hi = 9, i, ph, h, x, p;
    for (i = 0; i < 60; i++) {
      ph = (lo + hi) / 2;
      h = Math.pow(10, -ph);
      x = 4 * ca / 1000 / (h / k1 + 1 / act(1) + k2 / h / act(2) + k2 * k3 / h / h / act(3));
      p = 5 * Math.log10(ca / 1000 * act(2)) + 3 * Math.log10(x * k2 * k3 / h / h) + Math.log10(kw / h);
      if (p > Math.log10(2.35e-59)) hi = ph; else lo = ph;
    }
    return lo;
  }
  for (k = 9; k <= 300; k += 3) LINE.push([k / 100, balance(k / 100)]);

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var b = balance(v.ca), far = v.ph - b;
      return { balance: b, far: far, say: Math.abs(far) < 0.05 ? "still" : far > 0 ? "comes" : "goes" };
    },
    draw: function (v, m, t) {
      var words = WORDS[t.lang] || WORDS.en, out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], d = "", px, py, len;
      function x(ca) { return X0 + (X1 - X0) * ca / 3; }
      function y(p) { return Y0 - (Y0 - Y1) * (p - 4.4) / 2.2; }
      LINE.forEach(function (p, i) { d += (i ? "L" : "M") + x(p[0]).toFixed(1) + " " + y(p[1]).toFixed(1); });
      out.push('<path d="' + d + "L" + X1 + " " + Y1 + "L" + x(0.09) + " " + Y1 + 'Z" style="' + ink("fill", TEAL, 16) + '"/>');
      out.push('<path d="' + d + "L" + X1 + " " + Y0 + "L" + X0 + " " + Y0 + "L" + X0 + " " + Y1 + "L" + x(0.09) + " " + Y1 + 'Z" style="' + ink("fill", RED, 14) + '"/>');
      out.push('<path d="' + d + '" fill="none" stroke-width="2.2" style="' + ink("stroke", INK) + '"/>');
      [4.5, 5, 5.5, 6, 6.5].forEach(function (p) {
        out.push('<line x1="' + X0 + '" x2="' + X1 + '" y1="' + y(p) + '" y2="' + y(p) + '" stroke-width="0.4" style="' + ink("stroke", INK) + '"/>');
        out.push('<text class="lab" x="' + (X0 - 6) + '" y="' + (y(p) + 4) + '" text-anchor="end">' + (t.lang === "vi" ? String(p).replace(".", ",") : p) + "</text>");
      });
      [0, 1, 2, 3].forEach(function (c) { out.push('<text class="lab" x="' + x(c) + '" y="' + (Y0 + 16) + '" text-anchor="middle">' + c + "</text>"); });
      px = x(v.ca); py = y(v.ph);
      out.push('<line x1="' + px + '" x2="' + px + '" y1="' + py + '" y2="' + y(Math.min(m.balance, 6.6)) + '" stroke-width="1.2" stroke-dasharray="4 3" style="' + ink("stroke", INK) + '"/>');
      out.push('<circle cx="' + px + '" cy="' + py + '" r="6.5" stroke-width="2" style="' + ink("fill", m.say === "goes" ? RED : TEAL, 45) + ";" + ink("stroke", m.say === "goes" ? RED : TEAL) + '"/>');
      out.push('<text class="lab" x="' + X0 + '" y="18">' + words[1] + "</text>");
      out.push('<text class="lab" x="' + (X0 + X1) / 2 + '" y="' + (Y0 + 36) + '" text-anchor="middle">' + words[0] + "</text>");
      /* the tooth at the right, with the arrow */
      out.push('<rect x="356" y="150" width="70" height="50" stroke-width="1.4" style="' + ink("fill", "#64748B", 30) + ";" + ink("stroke", "#64748B") + '"/>');
      out.push('<text class="lab" x="391" y="180" text-anchor="middle">' + words[2] + "</text>");
      len = Math.min(70, 14 + 45 * Math.abs(m.far));
      if (m.say !== "still") {
        var up = m.say === "goes", top = 142 - len, colour = up ? RED : TEAL, tip = up ? top : 142, back = up ? top + 11 : 131;
        out.push('<line x1="391" x2="391" y1="' + (up ? 142 : top) + '" y2="' + back + '" stroke-width="5" style="' + ink("stroke", colour) + '"/>');
        out.push('<path d="M391 ' + tip + "L382 " + back + "L400 " + back + 'Z" style="' + ink("fill", colour) + '"/>');
        out.push('<text class="lab" x="391" y="' + (top - 10) + '" text-anchor="middle">' + words[up ? 3 : 4] + "</text>");
      }
      return out.join("");
    },
  };
})());
