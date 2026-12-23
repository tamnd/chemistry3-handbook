/* S15, chapter 6: one whole molecule comes in at each step, until the atoms on both sides fit.
   The numbers are in figure.yaml. The still twin is figs/S15/s15-06-balance-the-boxes.py. */
chbFigure("balance-the-boxes", (function () {
  var W = 400, H = 250, MARK = "#0F6868", COUNTS = "#B45309", BAD = "#B91C1C", R = 17;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, more) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (more || "") + ">" + s + "</text>"; }
  function ball(x, y, r, el) {
    return '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r.toFixed(1) + '" fill="' + (el === "O" ? "#C30503" : "#FFFFFF") + '" stroke="#1F2328" stroke-width="0.8"/>'
      + (el === "O" ? '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + (0.28 * r).toFixed(1) + '" fill="#FFFFFF"/>' : "");
  }
  function mol(x, y, r, name) {          // r is the radius of O, and H has 0.72 of it
    var h = 0.72 * r;
    if (name === "H2") return ball(x - 0.56 * r, y, h, "H") + ball(x + 0.56 * r, y, h, "H");
    if (name === "O2") return ball(x - 0.78 * r, y, r, "O") + ball(x + 0.78 * r, y, r, "O");
    return ball(x - 1.06 * r, y + 0.62 * r, h, "H") + ball(x + 1.06 * r, y + 0.62 * r, h, "H") + ball(x, y - 0.2 * r, r, "O");
  }
  function arrow(a, b, y) {
    return '<line stroke-width="2" ' + ink("stroke", MARK) + ' x1="' + a + '" y1="' + y + '" x2="' + (b - 6) + '" y2="' + y + '"/><path ' + ink("fill", MARK)
      + ' d="M' + b + "," + y + " L" + (b - 7) + "," + (y - 4) + " L" + (b - 7) + "," + (y + 4) + ' Z"/>';
  }
  function large(n) { return n === 1 ? "" : "<tspan " + ink("fill", COUNTS) + ' font-weight="bold">' + n + "</tspan>\u2009"; }
  function fits(x, y, el, a, b, vi) {
    var ok = a === b;
    return text("lab", x, y, el + ": " + a + (vi ? " và " : " and ") + b + "  " + (ok ? "\u2713" : "\u2717"), " " + ink("fill", ok ? MARK : BAD));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var h2 = v.step > 1 ? 2 : 1, water = v.step > 0 ? 2 : 1;
      return { hl: 2 * h2, hr: 2 * water, ol: 2, or: water, say: v.step === 0 ? "start" : v.step === 1 ? "water" : "done" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", h2 = m.hl / 2, water = m.or, i;
      function ring(x, y) { return '<rect fill="none" stroke-width="1.6" stroke-dasharray="4 3" ' + ink("stroke", COUNTS) + ' x="' + (x - 40) + '" y="' + (y - 26) + '" width="80" height="52" rx="8"/>'; }
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push('<rect class="axis" fill="none" x="15" y="12" width="160" height="150" rx="4"/><rect class="axis" fill="none" x="225" y="12" width="160" height="150" rx="4"/>');
      out.push(arrow(182, 218, 87));
      for (i = 0; i < h2; i++) out.push(mol(i ? 125 : 60, 50, R, "H2"));
      out.push(mol(95, 118, R, "O2"));
      for (i = 0; i < water; i++) out.push(mol(305, i ? 122 : 52, R, "H2O"));
      if (v.step === 1) out.push(ring(305, 124));
      if (v.step === 2) out.push(ring(125, 50));
      out.push(text("lab", 200, 190, large(h2) + "H\u2082 + O\u2082 \u2192 " + large(water) + "H\u2082O"));
      out.push(fits(120, 218, "H", m.hl, m.hr, vi) + fits(280, 218, "O", m.ol, m.or, vi));
      out.push(text("lab", 200, 242, v.step === 2 ? (vi ? "mọi nguyên tử đều khớp" : "all atoms fit") : (vi ? "chưa khớp" : "it does not fit yet")));
      return out.join("");
    },
  };
})());
