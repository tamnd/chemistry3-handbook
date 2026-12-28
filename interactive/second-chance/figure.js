/* B3, chapter 9: two tests with a payment between them. A nearly right partner falls off 100 times as fast as a right one. One dot stands for 100 partners.
   The still twin is figs/B3/b3-09-second-chance.py. */
chbFigure("second-chance", (function () {
  var W = 440, H = 340, GOOD = "#15803D", BAD = "#BE123C", GOLD = "#B45309", GREY = "#64748B", D = 100, X = [8, 160, 330], B = 102;
  function mix(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 76%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, hex) {
    return '<text class="lab" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="middle"' + (hex ? " " + mix("fill", hex) : "") + ">" + s + "</text>";
  }
  function says(n, vi) {                                     // whole numbers when large, two digits when small
    var s = n >= 99.5 ? String(Math.round(n)) : n >= 9.95 ? n.toFixed(0) : n.toPrecision(2);
    if (n < 0.095) s = n.toFixed(3);
    s = s.replace(/\B(?=(\d{3})+(?!\d)(?!.*\.))/g, ",");
    return vi ? s.replace(/^(\d),/, "$1").replace(",", "\u202f").replace(".", ",") : s;
  }
  function dots(x, y, n, hex) {
    var o = "", k, many = n > 0 && n < 100 ? 1 : Math.round(n / 100), r = n < 100 ? Math.max(0.9, 3.4 * Math.sqrt(n / 100)) : 3.4;
    for (k = 0; k < 100; k++) {
      o += '<circle cx="' + (x + 9.3 * (k % 10)).toFixed(1) + '" cy="' + (y + 8.4 * Math.floor(k / 10)).toFixed(1) + '" r="' + (k < many ? r.toFixed(2) : 0.7) + '" ' + mix("fill", k < many ? hex : "#94A3B8") + "/>";
    }
    return o;
  }
  function arrow(x0, y0, x1, y1, hex, faint) {
    var a = Math.atan2(y1 - y0, x1 - x0), c = Math.cos(a), s = Math.sin(a), p = [[-9, -4.5], [-9, 4.5]].map(function (q) { return (x1 + q[0] * c - q[1] * s).toFixed(1) + " " + (y1 + q[0] * s + q[1] * c).toFixed(1); });
    return '<g opacity="' + (faint ? 0.3 : 1) + '"><line x1="' + x0 + '" y1="' + y0 + '" x2="' + (x1 - 7 * c).toFixed(1) + '" y2="' + (y1 - 7 * s).toFixed(1) + '" stroke-width="2" ' + mix("stroke", hex) + '/><path d="M' + x1 + " " + y1 + "L" + p[0] + "L" + p[1] + 'Z" ' + mix("fill", hex) + "/></g>";
  }
  function shares(v) {
    var p = (10 - v.fall) / 10, q = (10 - v.fall) / (10 - v.fall + D * v.fall);
    return { right: [1e4, 1e4 * p, 1e4 * p * p], near: [1e4, 1e4 * q, 1e4 * q * q] };
  }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var s = shares(v), k = v.step < 2 ? 0 : v.step < 4 ? 1 : 2;
      return { right: s.right[k], near: s.near[k], one: s.right[k] / s.near[k], gtp: v.step < 3 ? 0 : s.right[1] + s.near[1], say: "s" + v.step };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", s = shares(v), done = v.step < 2 ? 0 : v.step < 4 ? 1 : 2, out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>';
      (vi ? ["lúc đến", "sau phép thử 1", "sau phép thử 2"] : ["they come", "after test 1", "after test 2"]).forEach(function (name, k) {
        var x = X[k], here = k <= done;
        out += '<g opacity="' + (here ? 1 : 0.35) + '"><rect x="' + x + '" y="6" width="' + B + '" height="268" rx="7" fill="' + GREY + '" fill-opacity="0.08" stroke-width="' + (k === done ? 2.2 : 1.1) + '" ' + mix("stroke", GREY) + "/>" + text(x + B / 2, 24, name);
        if (here) {
          out += dots(x + 9, 38, s.right[k], GOOD) + text(x + B / 2, 132, says(s.right[k], vi) + (vi ? " đúng" : " right"), GOOD);
          out += dots(x + 9, 152, s.near[k], BAD) + text(x + B / 2, 246, says(s.near[k], vi) + (vi ? "" : " nearly"), BAD) + text(x + B / 2, 262, vi ? "gần đúng" : "right", BAD);
        } else out += text(x + B / 2, 130, "?");
        out += "</g>";
      });
      out += arrow(113, 130, 157, 130, GREY, v.step < 2) + arrow(135, 142, 135, 294, GREY, v.step < 2);
      out += arrow(312, 130, 328, 130, GREY, v.step < 3) + '<line x1="263" y1="130" x2="270" y2="130" stroke-width="2" opacity="' + (v.step < 3 ? 0.3 : 1) + '" ' + mix("stroke", GREY) + "/>" + arrow(318, 142, 318, 294, GREY, v.step < 4);
      out += '<g opacity="' + (v.step < 3 ? 0.35 : 1) + '"><rect x="270" y="112" width="40" height="36" rx="5" fill="' + GOLD + '" fill-opacity="0.16" stroke="' + GOLD + '" stroke-width="' + (v.step === 3 ? 2.6 : 1.3) + '"/>' + text(290, 134.5, "GTP", GOLD) + "</g>";
      if (v.step > 1) out += text(135, 312, (vi ? "rơi ra: " : "fell off: ") + says(1e4 - s.right[1], vi) + (vi ? " đúng" : " right"));
      if (v.step > 3) out += text(330, 312, (vi ? "rơi ra: " : "fell off: ") + says(s.right[1] - s.right[2], vi) + (vi ? " đúng" : " right"));
      if (v.step > 4) out += text(W / 2, 334, (vi ? "Số GTP cho một amino acid đúng: " : "GTP for one right amino acid: ") + says((s.right[1] + s.near[1]) / s.right[2], vi));
      return out;
    },
  };
})());
