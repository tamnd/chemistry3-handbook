/* E2, chapter 5: a box over a city whose lid and wind the reader moves; see figure.yaml. The air in the box is mixed, so it has one colour, and
   it is drawn darker when the concentration is larger. */
chbFigure("move-the-lid", (function () {
  var W = 460, H = 290, X0 = 92, X1 = 340, Y0 = 244, HIGH = 1500, Y1 = 34, LONG = 20000, GIVES = 1;
  var RED = "#BE123C", BLUE = "#4F6D8F", BROWN = "#8A5A12", GREY = "#57534E";
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(x, y, s, anchor) { return '<text class="num" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function py(h) { return Y0 - (Y0 - Y1) * h / HIGH; }
  function arrow(x, y, long, hex, wide) {
    return '<path stroke="none" ' + ink("fill", hex) + ' d="M' + x.toFixed(1) + " " + (y - wide).toFixed(1) + "h" + (long - 9).toFixed(1) + "v-4l9 " + (4 + wide) + "l-9 " + (4 + wide) + "v-4h" + (9 - long).toFixed(1) + 'z"/>';
  }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var c = GIVES * LONG / (v.wind * v.lid), low = v.lid < 1000, calm = v.wind < 2;
      return { dirt: c, hours: LONG / v.wind / 3600,
        say: v.lid === 1000 && v.wind === 2 ? "begin" : low && v.wind === 2 ? "low" : calm && v.lid === 1000 ? "calm" : low && calm ? "both" : c <= 10 ? "open" : "against" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', top = py(v.lid), k, x, h;
      // the share of light that the dirty air takes away in the picture; it is a sign and not a measurement
      var dark = 0.06 + 0.7 * (1 - Math.exp(-m.dirt / 60)), long = 14 + 9 * v.wind;
      out += '<rect x="' + X0 + '" y="' + t.f2(top) + '" width="' + (X1 - X0) + '" height="' + t.f2(Y0 - top) + '" fill="' + BROWN + '" fill-opacity="' + dark.toFixed(3) + '"/>';
      for (k = 0; k <= HIGH; k += 500) out += '<line class="tick" x1="' + (X0 - 5) + '" y1="' + t.f2(py(k)) + '" x2="' + X0 + '" y2="' + t.f2(py(k)) + '"/>' + text(X0 - 9, py(k) + 4, t.num(k, 0), "end");
      out += '<path class="axis" fill="none" d="M' + X0 + " " + Y1 + "V" + Y0 + '"/><line class="axis" x1="' + X0 + '" y1="' + Y0 + '" x2="' + X1 + '" y2="' + Y0 + '"/>';
      for (k = 0; k < 7; k++) {
        x = X0 + 20 + 34 * k; h = 4 + 3 * ((k * 5) % 3);
        out += '<rect x="' + x + '" y="' + (Y0 - h) + '" width="13" height="' + h + '" ' + ink("fill", GREY) + "/>";
      }
      out += '<line stroke-width="3" ' + ink("stroke", RED) + ' x1="' + X0 + '" y1="' + t.f2(top) + '" x2="' + X1 + '" y2="' + t.f2(top) + '"/>';
      out += text(X0 - 8, 17, vi ? "độ cao, m" : "height, m", "end").replace('text-anchor="end"', 'text-anchor="middle"');
      out += text((X0 + X1) / 2, top - 8, vi ? "chiếc nắp" : "the lid");
      out += arrow(12, 226, long * 0.75, BLUE, 2) + arrow(X1 + 8, 226, long, BROWN, 2);
      out += text(398, 262, vi ? "đi ra" : "goes out") + text(40, 262, vi ? "sạch" : "clean");
      out += '<text class="num" x="402" y="120" text-anchor="middle" font-size="22" font-weight="bold" ' + ink("fill", BROWN) + ">" + t.num(m.dirt, m.dirt < 100 ? 1 : 0) + "</text>" + text(402, 140, "µg/m³");
      out += text((X0 + X1) / 2, 262, vi ? "thành phố dài 20 km" : "a city of 20 km");
      return out + text((X0 + X1) / 2, 280, vi ? "mỗi mét vuông thải 1 µg trong một giây" : "each square metre gives off 1 µg in a second");
    },
  };
})());
