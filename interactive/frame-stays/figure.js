/* M2, chapter 12: four steps of a layered titanate, from potassium between the layers to a void with flat faces. A flat model with few atoms.
   The still twin is figs/M2/m2-12-frame-stays.py. */
chbFigure("frame-stays", (function () {
  var W = 440, H = 300, X = 90, L = 260;
  function mix(kind, hex, part) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + " " + (part || 78) + '%, var(--paper, #ffffff))"'; }
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function sheet(x, y, wide) {
    var n = Math.round(wide / 20), p = [], k;
    for (k = 0; k <= n; k++) p.push((x + wide * k / n).toFixed(1) + "," + (y + (k % 2 ? 18 : 3)).toFixed(1));
    return '<rect x="' + x + '" y="' + y + '" width="' + wide + '" height="21" ' + mix("fill", "#0F6868", 26) + " " + ink("stroke", "#0F6868") + ' stroke-width="1.2"/><polyline fill="none" ' + ink("stroke", "#0F6868") + ' stroke-width="1.1" points="' + p.join(" ") + '"/>';
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) { return { guests: v.step < 3 ? 15 : 0, say: "s" + v.step }; },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, j, y, gap, r, hex;
      function word(x, q, s, side) { return '<text class="lab" x="' + x + '" y="' + q + '" text-anchor="' + (side || "middle") + '">' + s + "</text>"; }
      if (v.step < 3) {
        gap = v.step === 1 ? 66 : 58; r = v.step === 1 ? 17 : 12; hex = v.step === 1 ? "#86198F" : "#1E6091";
        for (j = 0; j < 4; j++) {
          y = 240 - 21 - j * gap; out += sheet(X, y, L);
          if (j < 3) for (i = 0; i < 5; i++) out += '<circle cx="' + (X + 30 + 50 * i) + '" cy="' + (y + 10.5 - gap / 2) + '" r="' + r + '" ' + mix("fill", hex, 40) + " " + ink("stroke", hex) + ' stroke-width="1.2"/>';
        }
        out += word(W / 2, 272, v.step === 1 ? (vi ? "ion potassium giữa các lớp" : "potassium ions between the layers") : (vi ? "ion H\u2083O\u207a giữa các lớp" : "H\u2083O\u207a ions between the layers"));
      } else if (v.step === 3) {
        for (j = 0; j < 4; j++) out += sheet(X, 219 - 24 * j, L);
        out += word(W / 2, 272, vi ? "các lớp đã khép lại" : "the layers have closed");
      } else {
        for (j = 0; j < 9; j++) {
          y = 219 - 24 * j;
          out += j > 2 && j < 6 ? sheet(X, y, 80) + sheet(X + L - 80, y, 80) : sheet(X, y, L);
        }
        out += word(X + L / 2, 138, vi ? "khoảng rỗng" : "void") + word(W / 2, 272, vi ? "cả tinh thể, với đường viền cũ" : "the whole crystal, with its old outline");
      }
      return out;
    },
  };
})());
