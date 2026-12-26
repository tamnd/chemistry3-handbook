/* A3, chapter 11: a glass that also feels sodium. See figure.yaml. */
chbFigure("add-the-other-ion", (function () {

  var W = 460, H = 330, X0 = 60, X1 = 440, TOP = 34, FLOOR = 272, INK = "#334155", BLUE = "#1D4ED8", ORANGE = "#C2410C";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function X(p) { return X0 + (X1 - X0) * (p - 8) / 6; }
  function Y(p) { return FLOOR - (FLOOR - TOP) * (p - 7.8) / 6.2; }
  function shown(p, v) { return -Math.log10(Math.pow(10, -p) + Math.pow(10, v.power) * v.sodium); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shown(v.ph, v), off = v.ph - s;
      return { shown: s, below: off, ratio: Math.pow(10, off), say: v.sodium === 0 ? "none" : off < 0.02 ? "hidden" : off < 0.3 ? "bends" : "lies" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], k, path = "", x = X(v.ph).toFixed(1);
      out.push('<path fill="none" stroke-width="1" ' + ink("stroke", INK) + ' d="M' + X0 + " " + TOP + "V" + FLOOR + "H" + X1 + '"/>');
      for (k = 8; k <= 14; k++) out.push(text("num", X(k), FLOOR + 16, String(k)), text("num", X0 - 8, Y(k) + 4, String(k), "end"));
      out.push(text("lab", (X0 + X1) / 2, FLOOR + 36, vi ? "pH thật" : "true pH"), text("lab", X0 - 40, 20, vi ? "pH trên màn hình" : "pH on the screen", "start"), text("lab", X1, FLOOR + 36, vi ? "mô hình" : "model", "end"));
      out.push('<path stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", BLUE) + ' d="M' + X(8) + " " + Y(8).toFixed(1) + "L" + X(14) + " " + Y(14).toFixed(1) + '"/>');
      for (k = 0; k <= 120; k++) path += (k ? "L" : "M") + X(8 + k / 20).toFixed(1) + " " + Y(shown(8 + k / 20, v)).toFixed(1);
      out.push('<path fill="none" stroke-width="2.4" stroke-linejoin="round" ' + ink("stroke", ORANGE) + ' d="' + path + '"/>');
      out.push('<path stroke-width="1.6" ' + ink("stroke", INK) + ' d="M' + x + " " + Y(v.ph).toFixed(1) + "V" + Y(m.shown).toFixed(1) + '"/>');
      out.push('<circle ' + ink("fill", BLUE) + ' cx="' + x + '" cy="' + Y(v.ph).toFixed(1) + '" r="4"/>', '<circle fill="none" stroke-width="2" ' + ink("stroke", ORANGE) + ' cx="' + x + '" cy="' + Y(m.shown).toFixed(1) + '" r="7"/>');
      out.push('<path stroke-width="1.6" stroke-dasharray="6 4" ' + ink("stroke", BLUE) + ' d="M76 50H104"/>', text("lab", 112, 54, vi ? "không có sodium" : "without sodium", "start"));
      out.push('<path stroke-width="2.4" ' + ink("stroke", ORANGE) + ' d="M76 72H104"/>', text("lab", 112, 76, vi ? "với sodium" : "with sodium", "start"));
      return out.join("");
    },
  };
})());
