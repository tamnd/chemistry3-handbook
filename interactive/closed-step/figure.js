/* B2, chapter 9: one enzyme of a row gets weaker, and the level before it rises. See figure.yaml. */
chbFigure("closed-step", (function () {

  var W = 460, H = 290, INK = "#334155", TEAL = "#0E7490", RED = "#B91C1C", BROWN = "#B45309";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  var FLOOR = 214, HIGH = 168, TOP = 2.0, WIDE = 58;                       // a full vessel is two Km
  var NAMES = ["ornithine", "citrulline", "argininosuccinate", "arginine"];

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var f = v.strength / 100, j = v.flow / 100, times = (1 - j) / (f - j);
      return { level: j / (f - j), times: times, flow: v.flow, say: v.strength - v.flow <= 5 ? "edge" : times < 3 ? "calm" : "high" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], fine = (v.flow / 100) / (1 - v.flow / 100), k, x, s, over, hex;
      for (k = 0; k < 4; k += 1) {
        x = 30 + 114 * k;
        s = k === 2 ? m.level : fine;
        over = s > TOP;
        hex = k === 2 && m.times >= 3 ? "#BE123C" : TEAL;
        out.push('<rect fill="' + hex + '" fill-opacity="0.5" x="' + x + '" y="' + (FLOOR - HIGH * Math.min(s, TOP) / TOP).toFixed(1) + '" width="' + WIDE + '" height="' + (HIGH * Math.min(s, TOP) / TOP).toFixed(1) + '"/>');
        out.push('<path fill="none" stroke-width="2" ' + ink("stroke", INK) + ' d="M' + x + " " + (FLOOR - HIGH) + "V" + FLOOR + "H" + (x + WIDE) + "V" + (FLOOR - HIGH) + '"/>');
        out.push('<path fill="none" stroke-width="1.6" stroke-dasharray="5 4" ' + ink("stroke", "#6B7280") + ' d="M' + (x - 6) + " " + (FLOOR - HIGH * fine / TOP).toFixed(1) + "h" + (WIDE + 12) + '"/>');
        if (over) out.push('<path fill="none" stroke-width="2.4" ' + ink("stroke", hex) + ' d="M' + (x + WIDE / 2) + " " + (FLOOR - HIGH + 14) + "v-30m-7 9l7 -9l7 9" + '"/>');
        out.push(text("lab", x + WIDE / 2, FLOOR + (k === 2 ? 40 : 20), NAMES[k]));
        if (k < 3) {
          out.push('<circle fill="none" stroke-width="' + (k === 2 ? (0.8 + 3 * v.strength / 100).toFixed(1) : "3.8") + '" ' + ink("stroke", k === 2 && v.strength < 100 ? "#BE123C" : INK) + ' cx="' + (x + 86) + '" cy="120" r="14"/>', text("lab", x + 86, 125, String(k + 1)));
          out.push('<path fill="none" stroke-width="' + (1 + 0.25 * v.flow).toFixed(2) + '" ' + ink("stroke", TEAL) + ' d="M' + (x + 70) + " 156h30m-8 -6l8 6l-8 6" + '"/>');
        }
      }
      out.push(text("lab", W / 2, H - 12, vi ? "nét đứt: mức khoẻ mạnh; số liệu của mô hình" : "dashed: the healthy level; numbers of a model"));
      return out.join("");
    },
  };
})());
