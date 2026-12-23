/* P3, chapter 2: one mole of nitrogen is warmed behind a locked or a free piston; see figure.yaml. The colours are those of
   figs/P3/p3-02-open-or-shut.py. */
chbFigure("open-or-shut", (function () {
  var W = 400, H = 240, CV = 20.8, CP = 29.2, T0 = 300;
  var WORK = "#1D4ED8", HOT = "#BE123C", GREY = "#64748B";

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2) { return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"/>'; }
  function rect(x, y, w, h, hex, o) { return '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + w.toFixed(1) + '" height="' + h.toFixed(1) + '" fill="' + hex + '" fill-opacity="' + o + '"/>'; }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var u = CV * v.dt, q = v.lid === 1 ? u : CP * v.dt;
      return { heat: q, work: u - q, energy: u, say: v.dt === 0 ? "start" : v.lid === 1 ? "locked" : "free" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = [], base = 200, h0 = 92, h = v.lid === 1 ? h0 : h0 * (T0 + v.dt) / T0, i, x, y, s = 118 / 2920;
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(rect(50, base - h, 90, h, HOT, 0.12 + 0.3 * v.dt / 100));
      // Fourteen molecules; they stay at the same places in the gas, and the gas gets higher.
      for (i = 0; i < 14; i++) {
        x = 58 + 74 * ((i * 0.7549 + 0.4) % 1); y = base - 7 - (h - 14) * ((i * 0.5698 + 0.2) % 1);
        out.push('<circle r="2.4" ' + ink("fill", WORK) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/><circle r="2.4" ' + ink("fill", WORK) + ' cx="' + t.f2(x + 3.4) + '" cy="' + t.f2(y + 1.8) + '"/>');
      }
      out.push('<path fill="none" stroke-width="2" ' + ink("stroke", GREY) + ' d="M50 56V200H140V56"/>', rect(51, base - h - 9, 88, 9, GREY, 0.85));
      if (v.lid === 1) out.push(rect(42, base - h - 15, 16, 5, GREY, 1), rect(132, base - h - 15, 16, 5, GREY, 1));
      else out.push('<line stroke-dasharray="3 3" stroke-width="1.2" ' + ink("stroke", GREY) + ' x1="50" y1="' + (base - h0) + '" x2="140" y2="' + (base - h0) + '"/>');
      out.push(text("lab", 95, 40, v.lid === 1 ? (vi ? "pít-tông bị khoá" : "locked piston") : (vi ? "pít-tông tự do" : "free piston")));
      out.push(text("num", 95, 218, (vi ? "nóng thêm " : "warmer by ") + v.dt + " K"));
      // Three bars with one scale.
      [[m.heat, HOT, "q"], [m.work, WORK, "w"], [m.energy, GREY, "ΔU"]].forEach(function (b, k) {
        var z = 156, a = Math.abs(b[0]) * s, up = b[0] >= 0;
        x = 196 + 68 * k;
        if (a > 0) out.push(rect(x, up ? z - a : z, 44, a, b[1], 0.7));
        out.push(text("num", x + 22, up ? z - a - 5 : z + a + 12, (b[0] > 0 ? "+" : b[0] < 0 ? "−" : "") + Math.round(Math.abs(b[0])) + " J"), text("lab", x + 22, 232, b[2]));
      });
      out.push(line("axis", 184, 156, 390, 156));
      return out.join("");
    }
  };
})());
