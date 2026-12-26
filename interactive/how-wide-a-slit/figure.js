/* A3, chapter 4: two yellow lines, each a picture of the slit; see figure.yaml. */
chbFigure("how-wide-a-slit", (function () {
  var W = 460, H = 270, X0 = 30, X1 = 440, LOW = 572, HIGH = 584, Y0 = 212, ONE = 50, SPACING = 2000, USUAL = 0.5, LINES = [576.96, 579.066], MIDDLE = (576.96 + 579.066) / 2, YELLOW = "#A16207";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }

  function px(nm) { return X0 + (X1 - X0) * (nm - LOW) / (HIGH - LOW); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var width = v.slit * SPACING / v.length * Math.pow(Math.cos(Math.asin(MIDDLE / SPACING)), 3);
      return { width: width, light: 100 * v.slit / USUAL, say: width < LINES[1] - LINES[0] ? "two" : "one" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', half = m.width / 2, a = LINES[0] - half, b = LINES[0] + half, c = LINES[1] - half, d = LINES[1] + half, k, way;
      function block(from, to, y, high, look) { return '<rect x="' + t.f2(px(from)) + '" width="' + t.f2(px(to) - px(from)) + '" y="' + y + '" height="' + high + '" ' + look + "/>"; }
      function up(n) { return t.f2(Y0 - ONE * n); }
      out += block(LOW, HIGH, 46, 38, 'style="fill:#111"') + block(a, b, 50, 30, 'style="fill:#CDB800"') + block(c, d, 50, 30, 'style="fill:#CDB800"');
      if (c < b) out += block(c, b, 50, 30, 'style="fill:#FFF176"');
      way = "M" + t.f2(X0) + " " + up(0) + "H" + t.f2(px(a)) + "V" + up(1) + (c < b ? "H" + t.f2(px(c)) + "V" + up(2) + "H" + t.f2(px(b)) + "V" + up(1) : "H" + t.f2(px(b)) + "V" + up(0) + "H" + t.f2(px(c)) + "V" + up(1)) + "H" + t.f2(px(d)) + "V" + up(0) + "H" + t.f2(X1);
      out += line("axis", X0, Y0, X1, Y0) + '<path fill="none" stroke-width="2.4" ' + ink("stroke", YELLOW) + ' d="' + way + '"/>';
      LINES.forEach(function (nm) { out += line("line", px(nm), 34, px(nm), 44) + text("num", px(nm), 29, t.num(nm, 1)); });
      for (k = LOW; k <= HIGH; k += 2) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 17, t.num(k, 0));
      return out + text("num", X0, 262, vi ? "trên: ảnh; dưới: ánh sáng" : "above: the picture; below: the light", "start") + text("num", X1, 262, vi ? "bước sóng, nm" : "wavelength, nm", "end");
    },
  };
})());
