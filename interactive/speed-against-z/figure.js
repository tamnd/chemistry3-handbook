/* P10, chapter 12: the speed of the innermost electron and the factor that follows, against the number of protons; see figure.yaml. The still picture is figs/P10/p10-12-shells.py (speed). */
chbFigure("speed-against-z", (function () {
  var W = 420, H = 250, TEAL = "#0F6868", GREY = "#6B7280", RED = "#BE123C", BLUE = "#1D4ED8";
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function line(a, b, x, y, hex, w, dash) { return '<line x1="' + a.toFixed(1) + '" y1="' + b.toFixed(1) + '" x2="' + x.toFixed(1) + '" y2="' + y.toFixed(1) + '" style="stroke-width:' + w + (dash ? ";stroke-dasharray:4 3" : "") + ";" + ink("stroke", hex) + '"/>'; }
  function text(x, y, s, a) { return '<text class="lab" x="' + x + '" y="' + y + '" text-anchor="' + (a || "middle") + '">' + s + "</text>"; }
  function factor(z) { return 1 / Math.sqrt(1 - z * z / 18769); }
  function px(z) { return 170 + 1.68 * z; }
  function py(f) { return 220 - 75 * (f - 1); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var z = Math.round(v.z), f = factor(z);
      return { speed: 100 * z / 137, factor: f, size: 100 / f, say: f < 1.05 ? "slow" : f < 1.3 ? "gold" : "edge" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", z = Math.round(v.z), out = ['<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>'], x = 76, y = 118, r = 52 / m.factor, d = "", k;
      // the innermost cloud: without the effect (dashed) and with it
      out.push('<circle cx="' + x + '" cy="' + y + '" r="52" style="fill:none;stroke-width:1.2;stroke-dasharray:4 3;' + ink("stroke", GREY) + '"/>');
      out.push('<circle cx="' + x + '" cy="' + y + '" r="' + r.toFixed(1) + '" style="fill-opacity:.3;stroke-width:1.8;' + ink("fill", TEAL) + ";" + ink("stroke", TEAL) + '"/>');
      out.push('<circle cx="' + x + '" cy="' + y + '" r="3" style="' + ink("fill", RED) + '"/>');
      out.push(text(x, 24, vi ? "đám mây trong cùng" : "the innermost cloud"));
      out.push(text(x, 196, vi ? "nét đứt: không kể" : "dashed: without the"), text(x, 212, vi ? "ảnh hưởng của tốc độ" : "effect of speed"));
      // the factor over the number of protons
      out.push(line(170, 220, 402, 220, GREY, 1.2), line(170, 220, 170, 40, GREY, 1.2), line(px(137), 220, px(137), 40, RED, 1, true));
      for (k = 0; k <= 128; k += 2) d += (k ? " L" : "M") + px(k).toFixed(1) + " " + py(factor(k)).toFixed(1);
      out.push('<path d="' + d + '" style="fill:none;stroke-width:1.8;' + ink("stroke", BLUE) + '"/>');
      [0, 40, 80, 120].forEach(function (j) { out.push(text(px(j).toFixed(1), 236, String(j))); });
      [1, 2, 3].forEach(function (j) { out.push(text(164, py(j) + 4, String(j), "end")); });
      out.push(text(164, 24, vi ? "hệ số, theo số proton" : "factor, against the number of protons", "start"));
      out.push(line(px(z), 220, px(z), py(m.factor), GREY, 1, true));
      out.push('<circle cx="' + px(z).toFixed(1) + '" cy="' + py(m.factor).toFixed(1) + '" r="5" style="' + ink("fill", TEAL) + '"/>');
      out.push(text(Math.max(px(z) - 8, 190).toFixed(1), (py(m.factor) - 10).toFixed(1), "Z = " + z, z < 22 ? "start" : "end"));
      return out.join("");
    },
  };
})());
