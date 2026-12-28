/* E3, chapter 1: the sorption curve with its three constants. The broken curve stays; see figure.yaml. */
chbFigure("isotherm-three-sliders", (function () {
  var W = 460, H = 250, X0 = 44, X1 = 436, Y0 = 200, Y1 = 34, MOST = 40, TEAL = "#0F6868", RED = "#BE123C", GREY = "#6B7280";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function gab(w, c, k, a) { return w * c * k * a / ((1 - k * a) * (1 - k * a + c * k * a)); }
  function px(a) { return X0 + (X1 - X0) * a; }
  function py(w) { return Y0 - (Y0 - Y1) * w / MOST; }
  function curve(w, c, k, t) {                                                                                      // ends where it leaves the picture
    var d = "", i, y;
    for (i = 0; i <= 190; i += 1) {
      y = gab(w, c, k, i / 200);
      if (y > MOST) break;
      d += (d ? "L" : "M") + t.f2(px(i / 200)) + " " + t.f2(py(y));
    }
    return d;
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var x = v.hold === 1 ? 0.5 : (Math.sqrt(v.hold) - 1) / (v.hold - 1);
      return { water: gab(v.first, v.hold, v.later, v.aw), full: x / v.later, say: v.hold > 2 ? "bend" : "flat" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, y = Math.min(m.water, MOST), x = px(v.aw);
      for (k = 0; k <= MOST; k += 10) out += line(k ? "grid" : "axis", X0, py(k), X1, py(k)) + text("num", X0 - 6, py(k) + 4, t.num(k, 0), "end");
      for (k = 0; k <= 5; k += 1) out += line("tick", px(k / 5), Y0, px(k / 5), Y0 + 4) + text("num", px(k / 5), Y0 + 18, t.num(k / 5, 1));
      out += '<path fill="none" stroke-width="1.5" stroke-dasharray="5 4" ' + ink("stroke", GREY) + ' d="' + curve(7, 15, 0.75, t) + '"/>';
      out += '<path fill="none" stroke-width="2.4" ' + ink("stroke", TEAL) + ' d="' + curve(v.first, v.hold, v.later, t) + '"/>';
      out += line("", x, Y0, x, py(y), ' stroke-width="1" ' + ink("stroke", RED));
      out += m.water > MOST ? '<path d="M' + t.f2(x) + " " + (Y1 - 9) + "l-6 11h12Z" + '" ' + ink("fill", RED) + "/>" : '<circle r="5" ' + ink("fill", RED) + ' cx="' + t.f2(x) + '" cy="' + t.f2(py(y)) + '"/>';
      return out + text("num", 8, 16, vi ? "nước, g trên 100 g chất khô" : "water, g per 100 g of dry matter", "start") + text("num", (X0 + X1) / 2, 240, vi ? "hoạt độ nước" : "water activity");
    },
  };
})());
