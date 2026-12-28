/* E3, chapter 11: survivors of Salmonella in curd on a scale with powers of ten, and one line that moves; see figure.yaml. */
chbFigure("slide-time-and-temperature", (function () {
  var W = 460, H = 250, X0 = 62, X1 = 440, Y0 = 200, Y1 = 34, LOW = 7, LONG = 40, RED = "#B91C1C", GREY = "#6B7280", INK = "#1F2328";
  var UP = ["", "¹", "²", "³", "⁴", "⁵", "⁶", "⁷"];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function tenth(temp) { return Math.pow(10, 6.339802244635915 - 0.09348538698765249 * temp); }
  function px(t) { return X0 + (X1 - X0) * t / LONG; }
  function py(k) { return Y1 + (Y0 - Y1) * k / LOW; }
  function fall(d, extra) { var end = Math.min(LONG, LOW * d); return line("", px(0), py(0), px(end), py(end / d), ' fill="none" ' + extra); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var d = tenth(v.temp), lost = v.time / d;
      return { d: d, lost: lost, say: lost < 4 ? "many" : lost < 7 ? "few" : "under" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(v.time), low = Math.min(m.lost, LOW), y = py(low);
      for (k = 0; k <= LOW; k += 1) out += line(k === LOW ? "axis" : "grid", X0, py(k), X1, py(k)) + text("num", X0 - 7, py(k) + 4, k ? "10⁻" + UP[k] : "1", "end");
      for (k = 0; k <= LONG; k += 10) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 18, t.num(k, 0));
      [54, 60, 65, 70].forEach(function (c) { out += fall(tenth(c), 'stroke-width="1.2" stroke-opacity="0.55" ' + ink("stroke", GREY)); });
      out += fall(m.d, 'stroke-width="2.6" ' + ink("stroke", RED));
      out += line("", x, Y0, x, y, ' stroke-width="1" ' + ink("stroke", GREY));
      if (m.lost > LOW) {                                                                                           // the point lies under the picture
        out += '<path ' + ink("fill", RED) + ' d="M' + t.f2(x - 6) + " " + (Y0 - 11) + "h12l-6 10z" + '"/>';
      } else {
        out += '<circle r="5" ' + ink("fill", INK) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>';
      }
      out += text("num", X0 - 40, 16, vi ? "phần còn sống" : "share that is left", "start") + text("num", X1, 16, vi ? "xám: 54, 60, 65, 70 °C" : "grey: 54, 60, 65, 70 °C", "end");
      return out + text("num", (X0 + X1) / 2, 240, vi ? "thời gian, phút" : "time in minutes");
    },
  };
})());
