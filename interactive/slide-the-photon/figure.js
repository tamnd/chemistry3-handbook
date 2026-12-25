/* P5, chapter 11: a photon of the chosen energy and three electrons of nitrogen with the prices 15.58, 16.70 and 18.75 eV. What the photon
   has left over is the motion of the electron, and the axis at the bottom shows where the line stands.
   The still picture is figs/P5/p5-11-slide-the-photon.py. */
chbFigure("slide-the-photon", (function () {
  var W = 400, H = 372, PRICE = [15.58, 16.70, 18.75], PHOTON = "#7E22CE", PAID = "#C2410C", MOTION = "#57606B";
  function Y(e) { return 268 - 6 * e; }
  function X(e) { return 60 + 12 * e; }
  function ink(kind, hex) { return kind + ":color-mix(in srgb, " + hex + " 78%, var(--ink, #1a1a1a))"; }
  function text(c, x, y, s, anchor, hex) {
    return '<text class="' + c + '"' + (hex ? ' style="' + ink("fill", hex) + '"' : "") + ' x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>";
  }
  function line(c, x1, y1, x2, y2, extra) {
    return '<line class="' + c + '" x1="' + x1.toFixed(1) + '" y1="' + y1.toFixed(1) + '" x2="' + x2.toFixed(1) + '" y2="' + y2.toFixed(1) + '"' + (extra || "") + "/>";
  }
  function box(x, top, height, hex, deep) {
    return '<rect x="' + x + '" width="36" y="' + top.toFixed(1) + '" height="' + height.toFixed(1) + '" stroke-width="1" fill-opacity="' + deep + '" style="' + ink("fill", hex) + ";" + ink("stroke", hex) + '"/>';
  }
  function left(photon, k) { return Math.max(0, Math.round(100 * (photon - PRICE[k])) / 100); }
  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var a = left(v.photon, 0), b = left(v.photon, 1), c = left(v.photon, 2);
      return { first: a, second: b, third: c, say: v.photon < PRICE[0] ? "none" : v.photon < PRICE[2] ? "some" : "all" };
    },
    draw: function (v, m, t) {
      var out = [], vi = t.lang === "vi", k, x, s, rest = [m.first, m.second, m.third], enough, top = Y(v.photon);
      out.push('<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>');
      out.push(line("tick", 46, 268, 46, 14) + line("tick", 46, 268, 392, 268));
      for (k = 0; k <= 40; k += 10) { out.push(line("tick", 41, Y(k), 46, Y(k)) + text("num", 37, Y(k) + 4, t.num(k, 0), "end")); }
      out.push(text("lab", 6, 12, "eV", "start"));
      s = ' stroke-width="3" style="' + ink("stroke", PHOTON) + '"';
      out.push(line("", 76, 268, 76, top + 4, s) + '<path d="M76 ' + (top - 4).toFixed(1) + " l-6 11 h12 z" + '" style="' + ink("fill", PHOTON) + '"/>');
      out.push(text("lab", 76, 284, "photon", "middle", PHOTON));
      for (k = 0; k < 3; k++) {
        x = 128 + 88 * k;
        enough = v.photon >= PRICE[k];
        out.push(line("ref", x - 14, Y(PRICE[k]), x + 82, Y(PRICE[k]), ' stroke-dasharray="4 3"'));
        out.push(box(x, Y(PRICE[k]), 268 - Y(PRICE[k]), PAID, enough ? 0.3 : 0.06));
        if (rest[k] > 0) out.push(box(x, top, Y(PRICE[k]) - top, MOTION, 0.4));
        out.push(text("num", x + 40, Y(8), t.num(PRICE[k], 2), "start", PAID));
        out.push(text("num", x + 40, enough ? Y(PRICE[k] + rest[k] / 2) + 1 - (rest[k] < 3 ? 7 : 0) : Y(PRICE[k]) - 6, enough ? t.num(rest[k], 2) : (vi ? "ở lại" : "stays"), "start", MOTION));
        out.push(text("lab", x + 18, 284, String(k + 1)));
        if (enough) out.push(line("", X(rest[k]), 340, X(rest[k]), 316, ' stroke-width="3" style="' + ink("stroke", MOTION) + '"') + text("num", X(rest[k]), 312, String(k + 1), "middle", MOTION));
      }
      out.push(line("tick", 60, 340, 380, 340));
      for (k = 0; k <= 25; k += 5) { out.push(line("tick", X(k), 340, X(k), 345) + text("num", X(k), 356, t.num(k, 0))); }
      out.push(text("lab", 220, 370, vi ? "động năng của electron, eV" : "motion of the electron, eV"));
      return out.join("");
    },
  };
})());
