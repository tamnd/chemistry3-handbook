/* P4, chapter 10: a box of molecules and one carrier that goes round. See figure.yaml. The colours are those of the
   volume (figs/P4/_p4.py). */
chbFigure("run-the-chain", (function () {

  var W = 460, H = 216;

  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) {
    return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line' + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  var LOOK = { H: [8, "#F3F4F6", "#4B5563"], Br: [12, "#D9A08A", "#7C2D12"] };      // radius, fill, edge
  function atom(x, y, s, t) {
    var a = LOOK[s];
    return '<circle r="' + a[0] + '" fill="' + a[1] + '" stroke="' + a[2] + '" stroke-width="1" cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>' +
      text("num", x, y + 3.6, s, "middle", ' style="fill:#111827"');
  }
  function row(out, y, name, n, one, two, t) {
    var i, x, gap = LOOK[one][0] + LOOK[two][0] - 1;
    out.push(text("lab", 84, y + 4, name, "end"));
    for (i = 0; i < n; i++) { x = 108 + 57 * (i % 6); out.push(atom(x, y + 30 * Math.floor(i / 6), one, t), atom(x + gap, y + 30 * Math.floor(i / 6), two, t)); }
    out.push(text("lab", 450, y + 4, t.num(n, 0), "end"));
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = v.half;
      return { turns: s / 2, h2: 6 - Math.floor((s + 1) / 2), br2: 6 - Math.floor(s / 2), hbr: s, carriers: 1,
        say: s === 0 ? "none" : s === 12 ? "done" : s % 2 ? "half" : "full" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", who = v.half % 2 ? "H" : "Br", r = LOOK[who][0];
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      row(out, 24, vi ? "hydrogen" : "hydrogen", m.h2, "H", "H", t);
      row(out, 62, vi ? "bromine" : "bromine", m.br2, "Br", "Br", t);
      row(out, 100, vi ? "sản phẩm" : "product", m.hbr, "H", "Br", t);
      out.push(line("grid", 14, 158, 450, 158));
      out.push(text("lab", 84, 190, vi ? "hạt mang" : "carrier", "end"), atom(116, 186, who, t));
      out.push('<circle r="2.6" ' + ink("fill", "#86198F") + ' cx="' + t.f2(116 + 0.72 * (r + 5)) + '" cy="' + t.f2(186 - 0.72 * (r + 5)) + '"/>');
      out.push(text("lab", 146, 190, v.half === 12 ? (vi ? "không còn chất nào để gặp" : "no partner is left") : v.half % 2 ? (vi ? "tiếp theo: giai đoạn 3, gặp Br₂" : "next: step 3, it meets Br₂") : (vi ? "tiếp theo: giai đoạn 2, gặp H₂" : "next: step 2, it meets H₂"), "start"));
      return out.join("");
    },
  };
})());
