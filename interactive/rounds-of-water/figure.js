/* Q2, chapter 2: the distance of the energy from its end after each round, with steps of ten; see figure.yaml. */
chbFigure("rounds-of-water", (function () {
  var W = 460, H = 270, X0 = 76, X1 = 436, Y0 = 228, Y1 = 28, RED = "#BE123C", GREY = "#6B7280", BLUE = "#1D4ED8", END = -74.9420799282;
  var E = [-73.285796, -74.8281253797, -74.9354879980, -74.9414777425, -74.9419719961, -74.9420560614, -74.9420744191, -74.9420786476, -74.9420796301, -74.9420798588, -74.9420799120, -74.9420799244];
  function ink(kind, hex) { return kind + '="' + hex + '" style="' + kind + ":color-mix(in srgb, " + hex + ' 78%, var(--ink, #1a1a1a))"'; }
  function text(c, x, y, s, anchor) { return '<text class="' + c + '" x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" text-anchor="' + (anchor || "middle") + '">' + s + "</text>"; }
  function line(c, x1, y1, x2, y2, extra) {
    return "<line" + (c ? ' class="' + c + '"' : "") + ' x1="' + x1.toFixed(2) + '" y1="' + y1.toFixed(2) + '" x2="' + x2.toFixed(2) + '" y2="' + y2.toFixed(2) + '"' + (extra || "") + "/>";
  }
  function rest(i) { return (E[i] - END) * 2625.5; }
  function px(i) { return X0 + (X1 - X0) * i / 11.5; }
  function py(k) { return Y0 - (Y0 - Y1) * (k + 5.2) / 9.2; }
  function high(i) { return py(Math.log(rest(i)) / Math.LN10); }

  return {
    view: "0 0 " + W + " " + H,
    model: function (v) {
      var i = Math.round(v.round), r = rest(i);
      return { energy: E[i], rest: r, say: i === 0 ? "start" : r > 1 ? "coarse" : r > 0.001 ? "line" : "done" };
    },
    draw: function (v, m, t) {
      var vi = t.lang === "vi", out = '<rect class="bg" x="0" y="0" width="' + W + '" height="' + H + '"/>', i, n = Math.round(v.round), k;
      out += line("axis", X0, Y0, X1, Y0) + line("axis", X0, Y0, X0, Y1 - 6);
      for (k = -5; k <= 4; k += 1) out += line("tick", X0 - 5, py(k), X0, py(k)) + text("num", X0 - 9, py(k) + 4, t.num(Math.pow(10, k), k < 0 ? -k : 0), "end");
      for (i = 0; i <= 11; i += 1) out += line("tick", px(i), Y0, px(i), Y0 + 5) + text("num", px(i), Y0 + 19, String(i));
      out += text("num", (X0 + X1) / 2, 264, vi ? "vòng" : "round") + text("num", 6, 14, vi ? "khoảng cách tới điểm cuối, kJ/mol" : "distance from the end, kJ/mol", "start");
      out += line("", X0, py(0), X1, py(0), ' stroke-width="1.2" stroke-dasharray="5 4" ' + ink("stroke", GREY));
      for (i = 1; i <= n; i += 1) out += line("", px(i - 1), high(i - 1), px(i), high(i), ' stroke-width="1.6" ' + ink("stroke", RED));
      for (i = 0; i <= 11; i += 1) {
        out += '<circle cx="' + t.f2(px(i)) + '" cy="' + t.f2(high(i)) + '" r="' + (i === n ? 6 : 3.5) + '" stroke-width="1.4" ' + (i === n ? ink("fill", BLUE) : (i < n ? 'fill="none" ' + ink("stroke", RED) : 'fill="none" stroke-opacity="0.45" ' + ink("stroke", GREY))) + "/>";
      }
      return out;
    },
  };
})());
