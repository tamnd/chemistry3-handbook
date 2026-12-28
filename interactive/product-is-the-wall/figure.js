/* M2, chapter 12: a layer of product between two solids grows with the root of the time. Model with D = 1e-15 m2/s. One quarter of the layer lies on the
   side of the magnesium oxide. The still twin is figs/M2/m2-12-product-is-the-wall.py. */
chbFigure("product-is-the-wall", (function () {
  var W = 440, H = 262, OLD = 128, K = 7.6, D = 1e-15;
  function mix(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var way = Math.sqrt(2 * D * v.h * 3600);
      return { thick: way * 1e6, speed: D / way * 3600 * 1e6, more: 3 * v.h, say: v.h < 10 ? "thin" : v.h < 50 ? "mid" : "thick" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', w = K * m.thick, a = OLD - w / 4, b = OLD + 3 * w / 4, k;
      function word(x, y, s, side) { return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (side || "start") + '">' + s + "</text>"; }
      function part(x0, x1, hex) { return '<rect x="' + x0.toFixed(1) + '" y="38" width="' + (x1 - x0).toFixed(1) + '" height="112" ' + mix("fill", hex, 28) + "/>"; }
      out += part(8, a, "#B45309") + part(a, b, "#0F6868") + part(b, W - 8, "#1E6091");
      for (k = 0; k < 2; k++) out += '<line x1="' + (k ? b : a).toFixed(1) + '" y1="38" x2="' + (k ? b : a).toFixed(1) + '" y2="150" ' + ink("stroke", "#0F6868") + ' stroke-width="1.6"/>';
      out += '<line x1="' + OLD + '" y1="30" x2="' + OLD + '" y2="158" ' + ink("stroke", "#4B5563") + ' stroke-width="1.4" stroke-dasharray="5 4"/>';
      out += word(OLD, 22, vi ? "ranh giới cũ" : "old border", "middle") + word(16, 98, "MgO") + word(W - 16, 98, "Al\u2082O\u2083", "end");
      out += '<line x1="' + a.toFixed(1) + '" y1="168" x2="' + b.toFixed(1) + '" y2="168" ' + ink("stroke", "#0F6868") + ' stroke-width="4"/>';
      out += word(b + 8, 173, (vi ? "lớp spinel: " : "spinel: ") + t.num(m.thick, 1) + " \u00b5m");
      out += word(8, 212, vi ? "Lúc này nó dày lên nhanh đến đâu" : "How fast it grows now");
      return out + '<rect x="8" y="224" width="' + (300 * m.speed / 1.35).toFixed(1) + '" height="14" ' + mix("fill", "#BE123C", 70) + "/>";
    },
  };
})());
