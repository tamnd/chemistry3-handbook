/* E1, chapter 10: a can of paint on a wall, and the wet and the dry film beside a hair; see figure.yaml.
   The still picture is figs/E1/e1-10-spread-the-can.py. */
chbFigure("spread-the-can", (function () {
  var W = 400, H = 220, PAINT = "#0F766E", WATER = "#0284C7", HAIR = "#7C2D12", FLOOR = 190, K = 0.38;
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 74%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, a) { return '<text class="' + c + '" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function decimals(s, t) {                                   // in Vietnamese a number in a label has a decimal comma
    return t.lang === "vi" ? s.replace(/>[^<>]+</g, function (w) { return w.replace(/(\d)\.(?=\d)/g, "$1,"); }) : s;
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var dry = (400 * v.l) / v.a;
      return { wet: (1000 * v.l) / v.a, dry: dry, water: (600 * v.l) / v.a, say: dry < 30 ? "thin" : dry > 50 ? "thick" : "right" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", i, n, x, y, wet = m.wet * K, dry = m.dry * K;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      // the wall: 40 fields of 5 square metres
      n = v.a / 5;
      for (i = 0; i < 40; i++) {
        x = 22 + 16 * (i % 8);
        y = 158 - 16 * Math.floor(i / 8);
        out.push('<rect x="' + x + '" y="' + y + '" width="15" height="15" stroke-width="0.7" ' + ink("stroke", "#71717A") + ' fill="' + PAINT + '" fill-opacity="' + (i < n ? 0.55 : 0) + '"/>');
      }
      out.push(text("lab", 86, 82, vi ? "tường" : "the wall"), text("num", 86, 192, v.a + " m²"));
      // the can: the paint in it before the work
      out.push('<rect x="66" y="18" width="40" height="44" rx="3" fill="none" stroke-width="1.6" ' + ink("stroke", "#52525B") + "/>");
      out.push('<rect x="68" y="' + (60 - 4 * v.l) + '" width="36" height="' + 4 * v.l + '" fill="' + PAINT + '" fill-opacity="0.55"/>');
      out.push(text("num", 114, 44, v.l + " L", "start"));
      // the films, large, on one floor
      out.push('<path d="M176 ' + FLOOR + 'H392" stroke-width="2" ' + ink("stroke", "#52525B") + "/>");
      out.push('<rect x="184" y="' + (FLOOR - wet) + '" width="62" height="' + wet + '" fill="' + WATER + '" fill-opacity="0.3" stroke-width="1" ' + ink("stroke", WATER) + "/>");
      out.push('<rect x="258" y="' + (FLOOR - dry) + '" width="62" height="' + dry + '" fill="' + PAINT + '" fill-opacity="0.6" stroke-width="1" ' + ink("stroke", PAINT) + "/>");
      out.push('<circle cx="358" cy="' + (FLOOR - 35 * K) + '" r="' + 35 * K + '" fill="' + HAIR + '" fill-opacity="0.5" stroke-width="1" ' + ink("stroke", HAIR) + "/>");
      out.push(text("num", 215, FLOOR - wet - 6, Math.round(m.wet) + " µm"), text("num", 289, FLOOR - dry - 6, Math.round(m.dry) + " µm"), text("num", 358, FLOOR - 70 * K - 6, "70 µm"));
      out.push(text("lab", 215, 208, vi ? "ướt" : "wet"), text("lab", 289, 208, vi ? "khô" : "dry"), text("lab", 358, 208, vi ? "sợi tóc" : "a hair"));
      return decimals(out.join(""), t);
    },
  };
})());
