/* E3, chapter 6: the rate of a whole enzyme, the share that is left, and their product. The broken curve keeps the first setting. See figure.yaml. */
chbFigure("hill-of-two-curves", (function () {
  var W = 460, H = 270, X0 = 44, X1 = 436, Y0 = 220, Y1 = 44, COLD = 20, HOT = 90, RED = "#BE123C", OCHRE = "#B45309", GREY = "#6B7280", BLUE = "#0369A1";
  var EA = 50000, ED = 155000, GAS = 8.314, K60 = Math.LN2 / 85.6;                                                 // J/mol, per minute at 60 °C
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor, extra) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '"' + (extra || "") + ">" + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function speed(temp) { return Math.exp(-EA / GAS * (1 / (temp + 273.15) - 1 / (HOT + 273.15))); }                // 1 at 90 °C
  function left(temp, min) { return Math.exp(-min * K60 * Math.exp(-ED / GAS * (1 / (temp + 273.15) - 1 / 333.15))); }
  function best(min) { return 1 / (1 / 333.15 - GAS * Math.log(EA / ED / min / K60) / ED) - 273.15; }
  function hill(temp, min) { var top = best(min); return speed(temp) * left(temp, min) / (speed(top) * left(top, min)); }
  function px(temp) { return X0 + (X1 - X0) * (temp - COLD) / (HOT - COLD); }
  function py(share) { return Y0 - (Y0 - Y1) * share; }
  function curve(f, t) {
    var d = "", k;
    for (k = COLD; k <= HOT; k += 0.5) d += (d ? "L" : "M") + t.f2(px(k)) + " " + t.f2(py(f(k)));
    return d;
  }
  function path(d, hex, extra) { return '<path fill="none" ' + ink("stroke", hex) + extra + ' d="' + d + '"/>'; }
  function dot(x, y, hex, t) { return '<circle r="4.5" ' + ink("fill", hex) + ' cx="' + t.f2(x) + '" cy="' + t.f2(y) + '"/>'; }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var top = best(v.time);
      return { top: top, left: 100 * left(v.temp, v.time), act: 100 * hill(v.temp, v.time), say: Math.abs(v.temp - top) <= 1 ? "top" : v.temp < top ? "below" : "above" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', k, x = px(v.temp);
      var names = vi ? [["tốc độ", OCHRE, 44, "start"], ["phần còn lại", BLUE, 240, "middle"], ["hoạt tính", RED, 436, "end"]]
        : [["rate", OCHRE, 44, "start"], ["share that is left", BLUE, 240, "middle"], ["activity", RED, 436, "end"]];
      for (k = 0; k <= 4; k += 1) out += line(k ? "grid" : "axis", X0, py(k / 4), X1, py(k / 4)) + (k % 2 ? "" : text("num", X0 - 6, py(k / 4) + 4, t.num(k / 4, k === 2 ? 1 : 0), "end"));
      for (k = COLD; k <= HOT; k += 10) out += line("tick", px(k), Y0, px(k), Y0 + 4) + text("num", px(k), Y0 + 18, t.num(k, 0));
      out += path(curve(function (c) { return hill(c, 10); }, t), GREY, ' stroke-width="1.5" stroke-dasharray="5 4"');
      out += path(curve(speed, t), OCHRE, ' stroke-width="1.8"');
      out += path(curve(function (c) { return left(c, v.time); }, t), BLUE, ' stroke-width="1.8" stroke-dasharray="2 3"');
      out += path(curve(function (c) { return hill(c, v.time); }, t), RED, ' stroke-width="2.6"');
      out += line("", x, Y0, x, Y1, ' stroke-width="1" ' + ink("stroke", GREY));
      out += dot(x, py(speed(v.temp)), OCHRE, t) + dot(x, py(left(v.temp, v.time)), BLUE, t) + dot(x, py(hill(v.temp, v.time)), RED, t);
      names.forEach(function (n) { out += text("num", n[2], 20, n[0], n[3], ' style="fill:color-mix(in srgb, ' + n[1] + ' 78%, var(--ink, #1a1a1a))"'); });
      return out + text("num", (X0 + X1) / 2, 258, vi ? "nhiệt độ, °C" : "temperature, °C");
    },
  };
})());
